import os

os.environ["DATABASE_URL_OVERRIDE"] = "sqlite+aiosqlite:///:memory:"
os.environ["APP_ENV"] = "test"

from fastapi.testclient import TestClient

from app.main import app


def test_health_returns_ok() -> None:
    with TestClient(app) as client:
        response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_public_registration_profile_and_real_field_flow() -> None:
    account = {
        "callsign": "Viper Test",
        "first_name": "Laura",
        "last_name": "Santos Pérez",
        "email": "new.player@iberianops.demo",
        "phone": "+34 612 345 678",
        "password": "NuevoDemo2026!",
        "privacy_accepted": True,
        "marketing_consent": False,
    }
    with TestClient(app) as client:
        assert client.get("/api/v1/registrations/me").status_code == 401

        matches = client.get("/api/v1/matches").json()
        field = matches[0]["field"]
        assert field["slug"] == "terradillos-2"
        assert field["locality"] == "Terradillos"
        assert field["province"] == "Salamanca"
        assert field["postal_code"] == "37882"
        assert field["latitude"] == 40.8378518
        assert field["longitude"] == -5.541386
        assert field["google_maps_url"].endswith("!3d40.8378518!4d-5.541386")

        created = client.post("/api/v1/auth/register", json=account)
        assert created.status_code == 201
        body = created.json()
        assert body["user"]["role"] == "PLAYER"
        assert body["user"]["callsign"] == "Viper Test"
        assert body["user"]["email_verified"] is False
        headers = {"Authorization": f"Bearer {body['access_token']}"}
        assert client.get("/api/v1/auth/me", headers=headers).json()["email"] == account["email"]

        duplicate_email = {**account, "callsign": "Another Callsign"}
        duplicate = client.post("/api/v1/auth/register", json=duplicate_email)
        assert duplicate.status_code == 409
        assert duplicate.json()["detail"] == "Ya existe una cuenta con este email."

        duplicate_callsign = {
            **account,
            "email": "another.player@iberianops.demo",
            "callsign": "vIPER tEST",
        }
        duplicate = client.post("/api/v1/auth/register", json=duplicate_callsign)
        assert duplicate.status_code == 409
        assert duplicate.json()["detail"] == "Este alias ya está en uso."

        forbidden_role = {
            **account,
            "email": "not.admin@iberianops.demo",
            "callsign": "Not Admin",
            "role": "ADMIN",
        }
        assert client.post("/api/v1/auth/register", json=forbidden_role).status_code == 422

        updated = client.patch(
            "/api/v1/users/me",
            headers=headers,
            json={
                "callsign": "Viper Edit",
                "first_name": "Laura",
                "last_name": "Santos Pérez",
                "phone": "+34 699 888 777",
            },
        )
        assert updated.status_code == 200
        assert updated.json()["callsign"] == "Viper Edit"
        assert updated.json()["phone"] == "+34 699 888 777"

        login = client.post(
            "/api/v1/auth/login",
            json={"email": account["email"], "password": account["password"]},
        )
        assert login.status_code == 200
        assert login.json()["user"]["callsign"] == "Viper Edit"

        replica = client.post(
            "/api/v1/replicas",
            headers=headers,
            json={
                "model": "M4 Registro",
                "platform": "M4",
                "replica_type": "AEG",
                "category": "Fusil",
                "primary": True,
            },
        )
        assert replica.status_code == 201

        camouflage = client.get("/api/v1/camouflages").json()[0]
        registration = client.post(
            f"/api/v1/matches/{matches[0]['id']}/registrations",
            headers=headers,
            json={
                "camouflage_id": camouflage["id"],
                "team_id": camouflage["recommended_team"]["id"],
                "role": "FUSILERO",
                "replica_id": replica.json()["id"],
                "rental_needed": False,
            },
        )
        assert registration.status_code == 201
        assert registration.json()["match"]["google_maps_url"] == field["google_maps_url"]


def test_player_registration_and_admin_checkin_flow() -> None:
    with TestClient(app) as client:
        player_login = client.post(
            "/api/v1/auth/login",
            json={"email": "player@iberianops.demo", "password": "IopDemo2026!"},
        )
        assert player_login.status_code == 200
        player_headers = {"Authorization": f"Bearer {player_login.json()['access_token']}"}

        matches = client.get("/api/v1/matches").json()
        match = next(row for row in matches if row["slug"] == "partida-terradillos-30-agosto-2026")
        assert match["registered"] == 47
        assert match["price"] == 10
        assert [mode["name"] for mode in match["modes"]] == [
            "Mata Mata",
            "Baja Confirmada",
            "Demolición",
        ]

        replicas = client.get("/api/v1/replicas", headers=player_headers).json()
        camouflage = client.get("/api/v1/camouflages").json()[0]
        registration_response = client.post(
            f"/api/v1/matches/{match['id']}/registrations",
            headers=player_headers,
            json={
                "camouflage_id": camouflage["id"],
                "team_id": camouflage["recommended_team"]["id"],
                "role": "FUSILERO",
                "replica_id": replicas[0]["id"],
                "rental_needed": False,
            },
        )
        assert registration_response.status_code == 201
        registration = registration_response.json()
        assert registration["total"] == 10
        assert registration["payment_status"] == "PENDING"

        admin_login = client.post(
            "/api/v1/auth/login",
            json={"email": "admin@iberianops.demo", "password": "IopDemo2026!"},
        ).json()
        admin_headers = {"Authorization": f"Bearer {admin_login['access_token']}"}
        checkin = client.patch(
            f"/api/v1/admin/checkin/{registration['id']}",
            headers=admin_headers,
            json={"attendance_status": "PRESENT", "payment_status": "PAID_CASH"},
        )
        assert checkin.status_code == 200
        assert checkin.json()["registration"]["status"] == "PRESENT"
        assert checkin.json()["registration"]["payment_status"] == "PAID_CASH"
        assert checkin.json()["registration"]["audit"][0]["actor_email"] == "admin@iberianops.demo"


def test_replica_crud_and_rental_request() -> None:
    with TestClient(app) as client:
        token = client.post(
            "/api/v1/auth/login",
            json={"email": "player@iberianops.demo", "password": "IopDemo2026!"},
        ).json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        created = client.post(
            "/api/v1/replicas",
            headers=headers,
            json={
                "model": "Demo CQB",
                "platform": "M4",
                "replica_type": "AEG",
                "category": "Fusil",
                "primary": False,
                "notes": "Creada desde tests",
            },
        )
        assert created.status_code == 201
        assert created.json()["model"] == "Demo CQB"
        assert any(
            row["id"] == created.json()["id"]
            for row in client.get("/api/v1/replicas", headers=headers).json()
        )

        match = next(
            row
            for row in client.get("/api/v1/matches").json()
            if row["slug"] == "partida-terradillos-13-septiembre-2026"
        )
        camouflage = client.get("/api/v1/camouflages").json()[1]
        platform = client.get("/api/v1/rentals/platforms").json()[0]
        registration = client.post(
            f"/api/v1/matches/{match['id']}/registrations",
            headers=headers,
            json={
                "camouflage_id": camouflage["id"],
                "team_id": camouflage["recommended_team"]["id"],
                "role": "FUSILERO",
                "replica_id": created.json()["id"],
                "rental_needed": True,
                "rental_platform_id": platform["id"],
                "rental_notes": "Necesito máscara completa",
            },
        )
        assert registration.status_code == 201
        assert registration.json()["total"] == 30
        assert registration.json()["rental_status"] == "PENDING"
        assert registration.json()["rental"]["status"] == "PENDING_VALIDATION"

        organizer_token = client.post(
            "/api/v1/auth/login",
            json={"email": "organizer@iberianops.demo", "password": "IopDemo2026!"},
        ).json()["access_token"]
        organizer_headers = {"Authorization": f"Bearer {organizer_token}"}
        rental_id = registration.json()["rental"]["id"]
        validated = client.patch(
            f"/api/v1/admin/rentals/{rental_id}",
            headers=organizer_headers,
            json={"status": "VALIDATED"},
        )
        assert validated.status_code == 200
        delivered = client.patch(
            f"/api/v1/admin/checkin/{registration.json()['id']}",
            headers=organizer_headers,
            json={"rental_status": "DELIVERED"},
        )
        assert delivered.json()["registration"]["rental_status"] == "DELIVERED"
        returned = client.patch(
            f"/api/v1/admin/checkin/{registration.json()['id']}",
            headers=organizer_headers,
            json={"rental_status": "RETURNED"},
        )
        assert returned.json()["registration"]["rental_status"] == "RETURNED"


def test_organizer_can_create_edit_and_cancel_a_match() -> None:
    with TestClient(app) as client:
        token = client.post(
            "/api/v1/auth/login",
            json={"email": "organizer@iberianops.demo", "password": "IopDemo2026!"},
        ).json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        modes = client.get("/api/v1/game-modes").json()
        mode_ids = [row["id"] for row in modes[:3]]
        payload = {
            "title": "Jornada configurable",
            "type": "STANDARD",
            "date": "2027-02-14",
            "start_time": "09:00",
            "expected_end_time": "14:00",
            "capacity": 70,
            "price": 10,
            "game_mode_ids": mode_ids,
            "support_limit": 3,
            "dmr_limit": 2,
            "sniper_limit": 1,
            "status": "DRAFT",
        }
        created = client.post("/api/v1/admin/matches", headers=headers, json=payload)
        assert created.status_code == 201
        match_id = created.json()["id"]

        payload.update({"title": "Jornada configurable editada", "dmr_limit": 4})
        updated = client.put(f"/api/v1/admin/matches/{match_id}", headers=headers, json=payload)
        assert updated.status_code == 200
        assert updated.json()["title"] == "Jornada configurable editada"
        assert {row["limit"] for row in updated.json()["role_quotas"] if row["role"] == "DMR"} == {
            4
        }

        cancelled = client.patch(
            f"/api/v1/admin/matches/{match_id}/status",
            headers=headers,
            json={"status": "CANCELLED"},
        )
        assert cancelled.status_code == 200
        assert cancelled.json()["status"] == "CANCELLED"


def test_community_operations_waitlist_and_continuous_improvement_flow() -> None:
    with TestClient(app) as client:
        rules = client.get("/api/v1/role-rules")
        assert rules.status_code == 200
        assert [(row["role"], row["max_joules"], row["minimum_distance_m"]) for row in rules.json()] == [
            ("SECUNDARIA", 0.84, 0),
            ("FUSILERO", 1.14, 5),
            ("APOYO", 1.49, 15),
            ("DMR", 1.88, 20),
            ("SNIPER", 2.81, 30),
        ]

        camouflages = client.get("/api/v1/camouflages").json()
        assert len([row for row in camouflages if row["side"] == "BOSCOSO"]) == 17
        assert len([row for row in camouflages if row["side"] == "ARIDO"]) == 19
        assert {row["name"] for row in camouflages} >= {
            "Multicam Tropic",
            "MARPAT WL",
            "A-TACS AU",
            "Chocolate Chip",
        }

        rentals = client.get("/api/v1/rentals/platforms").json()
        assert rentals[0]["configuration_complete"] is True
        assert rentals[0]["contents"] == [
            "Réplica",
            "Correa",
            "4 cargadores Mid-Cap",
            "Batería LiPo 11,1 V",
            "1000 BBs",
            "Tico-tico",
            "Chest rig",
            "Pañuelo rojo",
            "Gafas",
            "Máscara de rejilla",
        ]
        assert rentals[2]["configuration_complete"] is False

        player_login = client.post(
            "/api/v1/auth/login",
            json={"email": "player@iberianops.demo", "password": "IopDemo2026!"},
        ).json()
        player_headers = {"Authorization": f"Bearer {player_login['access_token']}"}
        registrations = client.get("/api/v1/registrations/me", headers=player_headers).json()

        scripted = next(row for row in registrations if row["match"]["slug"] == "operation-broken-signal")
        assert scripted["squad"]["name"].startswith("Escuadra")
        assert scripted["objectives"]
        assert scripted["briefing_read_at"] is None
        briefing = client.post(
            f"/api/v1/registrations/{scripted['id']}/briefing/read", headers=player_headers
        )
        assert briefing.status_code == 200
        assert briefing.json()["read_count"] == 24

        finished = next(row for row in registrations if row["match"]["status"] == "FINISHED")
        assert finished["feedback_submitted"] is False
        feedback = client.post(
            f"/api/v1/matches/{finished['match_id']}/feedback",
            headers=player_headers,
            json={
                "rating": 5,
                "objectives_clear": "YES",
                "balanced": True,
                "organization": "YES",
                "would_return": True,
                "comment": "Flujo de feedback verificado desde la prueba de integración.",
            },
        )
        assert feedback.status_code == 200

        waiting_login = client.post(
            "/api/v1/auth/login",
            json={"email": "jugador28@iop.demo", "password": "IopDemo2026!"},
        ).json()
        waiting_headers = {"Authorization": f"Bearer {waiting_login['access_token']}"}
        waitlist = client.get("/api/v1/waitlist/me", headers=waiting_headers).json()
        assert waitlist[0]["status"] == "WAITING"
        full_registration = next(
            row for row in registrations if row["match"]["slug"] == "jornada-lista-espera-demo"
        )
        cancelled = client.post(
            f"/api/v1/registrations/{full_registration['id']}/cancel", headers=player_headers
        )
        assert cancelled.status_code == 200
        promoted = client.get("/api/v1/waitlist/me", headers=waiting_headers).json()[0]
        assert promoted["status"] == "PROMOTED"
        assert promoted["promoted_registration_id"] is not None
        notifications = client.get("/api/v1/notifications/me", headers=waiting_headers).json()
        assert notifications[0]["kind"] == "WAITLIST_PROMOTED"

        organizer_login = client.post(
            "/api/v1/auth/login",
            json={"email": "organizer@iberianops.demo", "password": "IopDemo2026!"},
        ).json()
        organizer_headers = {"Authorization": f"Bearer {organizer_login['access_token']}"}
        insights = client.get("/api/v1/admin/insights", headers=organizer_headers)
        assert insights.status_code == 200
        assert insights.json()["community"]["feedback_responses"] >= 23

        aar = client.get(f"/api/v1/matches/{finished['match']['slug']}/aar")
        assert aar.status_code == 200
        assert aar.json()["summary"]
