from __future__ import annotations

from datetime import date, datetime, time, timedelta
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.platform.models import (
    AttendanceIncident,
    BriefingAcknowledgement,
    Camouflage,
    ChronoCheck,
    Gallery,
    GameField,
    GameMode,
    Match,
    MatchFeedback,
    MatchGameMode,
    MatchObjective,
    MatchRoleQuota,
    Registration,
    RentalPlatform,
    RentalRequest,
    Replica,
    RoleRule,
    Squad,
    Team,
    User,
    WaitlistEntry,
)
from app.modules.platform.security import hash_password

DEMO_PASSWORD = "IopDemo2026!"


async def seed_demo(session: AsyncSession) -> None:
    if await session.scalar(select(func.count(User.id))):
        await enrich_demo(session)
        return

    field = GameField(
        name="Terradillos 2.0",
        slug="terradillos-2",
        description="Campo principal de Iberian Ops Project: bosque, claros y zonas de objetivo preparadas para jornadas ágiles y seguras.",
        locality="Terradillos",
        province="Salamanca",
        postal_code="37882",
        latitude=Decimal("40.8378518"),
        longitude=Decimal("-5.541386"),
        google_maps_url="https://www.google.com/maps/place/37882+Terradillos,+Salamanca/@40.8550027,-5.555034,340m/data=!3m1!1e3!4m6!3m5!1s0xd3f3d428fda70d3:0xfec8f1975f2f9c0a!8m2!3d40.8378518!4d-5.541386",
        image_url="/images/hero-squad.png",
        active=True,
        location="Terradillos, Salamanca — 37882",
        coordinates="40.8378518, -5.541386",
        arrival_instructions="Accede desde Terradillos por el camino señalizado. El punto de reunión y aparcamiento abre a las 08:30.",
        specific_rules="Protección ocular obligatoria en zona de juego. Respeta las indicaciones de la organización y las distancias de seguridad.",
        external_location_url="https://www.google.com/maps/place/37882+Terradillos,+Salamanca/@40.8550027,-5.555034,340m/data=!3m1!1e3!4m6!3m5!1s0xd3f3d428fda70d3:0xfec8f1975f2f9c0a!8m2!3d40.8378518!4d-5.541386",
    )
    red = Team(
        name="Equipo Rojo",
        slug="rojo",
        description="Uniformidades boscosas, patrones oscuros y tonos verdes intensos.",
        color="#b86156",
    )
    arid = Team(
        name="Equipo Árido",
        slug="arido",
        description="Uniformidades claras, tonos arena, Multicam y patrones desérticos.",
        color="#d5bd8d",
    )
    session.add_all([field, red, arid])
    await session.flush()

    camouflage_rows = [
        ("Woodland", "WOODLAND", red.id, "Boscoso clásico de verdes, marrones y negro."),
        ("Flecktarn", "DARK", red.id, "Patrón moteado de tonalidades oscuras."),
        ("DPM", "WOODLAND", red.id, "Patrón boscoso británico de alto contraste."),
        ("Vegetato oscuro", "DARK", red.id, "Vegetato en su variante de tonos intensos."),
        ("Negro / verde liso", "SOLID", red.id, "Prendas lisas de predominio oscuro."),
        ("Multicam", "MULTICAM", arid.id, "Patrón polivalente de base clara."),
        ("Desert", "ARID", arid.id, "Familia de patrones para terreno seco."),
        ("AOR1", "ARID", arid.id, "Patrón digital de arena y marrón."),
        ("Coyote / tan", "SOLID", arid.id, "Prendas lisas en tonos arena."),
        (
            "Otro patrón claro",
            "OTHER",
            arid.id,
            "Uniformidad clara pendiente de revisión por organización.",
        ),
    ]
    camouflages = [
        Camouflage(name=name, family=family, recommended_team_id=team, description=description)
        for name, family, team, description in camouflage_rows
    ]
    session.add_all(camouflages)

    mode_rows = [
        (
            "Mata Mata",
            "Calentamiento",
            "Eliminación sencilla para probar réplicas, reconocer el terreno y equilibrar equipos.",
        ),
        (
            "Baja Confirmada",
            "Modo principal",
            "Las bajas solo puntúan al recuperar su identificador.",
        ),
        (
            "Demolición",
            "Modo principal",
            "Un equipo debe instalar y proteger el objetivo durante el tiempo indicado.",
        ),
        (
            "Colina Hamburguesa",
            "Control de posición",
            "Control continuado de la posición central por intervalos.",
        ),
        ("Captura la Bandera", "Objetivo móvil", "Recupera la bandera rival y llévala a tu base."),
        ("Dominación", "Control de zona", "Suma tiempo manteniendo las zonas señalizadas."),
        (
            "Ataque / Defensa",
            "Frentes asimétricos",
            "Un equipo avanza por sectores y el otro sostiene posiciones.",
        ),
        ("Recuperación de objetivo", "Búsqueda", "Localiza, asegura y extrae un objetivo físico."),
        ("Control de zona", "Posiciones", "Activa y conserva varias posiciones del campo."),
    ]
    modes = [
        GameMode(name=name, description=description, rules=rules)
        for name, description, rules in mode_rows
    ]
    session.add_all(modes)

    rental_platforms = [
        RentalPlatform(
            name=f"Plataforma de alquiler {index}",
            description="Kit completo de iniciación con réplica AEG, máscara, cargador y batería.",
            image_url="/images/rental-kit.png",
            units_available=1,
            status="AVAILABLE",
            notes="Entrega tras validación de la organización.",
        )
        for index in range(1, 5)
    ]
    session.add_all(rental_platforms)
    await session.flush()

    demo_hash = hash_password(DEMO_PASSWORD)
    demo_users = [
        User(
            email="player@iberianops.demo",
            hashed_password=demo_hash,
            role="PLAYER",
            alias="Ghost",
            callsign="Ghost",
            first_name="Erick",
            last_name="González",
            phone="600 100 101",
            usual_team_id=red.id,
            usual_camouflage_id=camouflages[0].id,
            games_played=12,
            privacy_accepted_at=datetime.now(),
            email_verified=True,
        ),
        User(
            email="organizer@iberianops.demo",
            hashed_password=demo_hash,
            role="ORGANIZER",
            alias="Ranger",
            callsign="Ranger",
            first_name="Lucía",
            last_name="Santos",
            phone="600 100 102",
            games_played=28,
            privacy_accepted_at=datetime.now(),
            email_verified=True,
        ),
        User(
            email="admin@iberianops.demo",
            hashed_password=demo_hash,
            role="ADMIN",
            alias="Control",
            callsign="Control",
            first_name="David",
            last_name="Martín",
            phone="600 100 103",
            games_played=36,
            privacy_accepted_at=datetime.now(),
            email_verified=True,
        ),
    ]
    aliases = [
        "Raptor",
        "Viking",
        "Fenrir",
        "Wolf",
        "Cobra",
        "Nomad",
        "Reaper",
        "Bravo",
        "Echo",
        "Hawk",
        "Lince",
        "Odin",
        "Mamba",
        "Atlas",
        "Frost",
        "Búho",
        "Raven",
        "Delta",
        "Nexus",
        "Bishop",
        "Pixel",
        "Kilo",
        "Sierra",
        "Tango",
        "Maverick",
        "Dingo",
        "Zero",
        "Fox",
        "Iris",
        "Cosmo",
        "Galo",
        "Norte",
        "Puma",
        "Sombra",
        "Volt",
        "Ares",
        "Nómada",
        "Rio",
        "Loki",
        "Khan",
        "Boreal",
        "Pardo",
        "Trueno",
        "Celta",
        "Ámbar",
        "Tritón",
        "Draco",
        "Morse",
        "Garra",
        "Orión",
        "Mito",
        "Juno",
    ]
    first_names = [
        "Álex",
        "Marta",
        "Pablo",
        "Sara",
        "Diego",
        "Elena",
        "Jorge",
        "Nuria",
        "Iván",
        "Laura",
    ]
    last_names = [
        "García",
        "Martín",
        "Sánchez",
        "Domínguez",
        "Prieto",
        "Hernández",
        "López",
        "Ruiz",
    ]
    for index, alias in enumerate(aliases):
        demo_users.append(
            User(
                email=f"jugador{index + 1:02d}@iop.demo",
                hashed_password=demo_hash,
                role="PLAYER",
                alias=alias,
                callsign=alias,
                first_name=first_names[index % len(first_names)],
                last_name=last_names[index % len(last_names)],
                phone=f"6{index + 10:02d} {200 + index:03d} {300 + index:03d}",
                usual_team_id=red.id if index % 2 == 0 else arid.id,
                usual_camouflage_id=camouflages[index % len(camouflages)].id,
                games_played=(index * 3) % 31,
                privacy_accepted_at=datetime.now(),
                email_verified=True,
            )
        )
    session.add_all(demo_users)
    await session.flush()

    ghost_replica = Replica(
        user_id=demo_users[0].id,
        nickname="Principal",
        manufacturer="Novritsch",
        model="SSR63 A2",
        platform="G36",
        replica_type="AEG",
        category="Fusil",
        primary=True,
        notes="Batería LiPo y punto rojo.",
    )
    ghost_sidearm = Replica(
        user_id=demo_users[0].id,
        nickname="Secundaria",
        manufacturer="Tokyo Marui",
        model="Hi-Capa 5.1",
        platform="Hi-Capa",
        replica_type="GBB",
        category="Pistola",
        primary=False,
        notes="",
    )
    session.add_all([ghost_replica, ghost_sidearm])
    await session.flush()

    today = date.today()
    match_rows = [
        Match(
            title="Partida de hoy — jornada demo",
            slug=f"partida-hoy-{today.isoformat()}",
            type="STANDARD",
            description="Jornada operativa preparada para demostrar el control de asistencia, efectivo y alquileres desde el campo.",
            short_description="Control de campo en tiempo real desde móvil o tablet.",
            game_field_id=field.id,
            date=today,
            start_time=time(9, 0),
            expected_end_time=time(14, 0),
            capacity=60,
            price=Decimal("10.00"),
            status="REGISTRATION_OPEN",
            cover_image="/images/hero-squad.png",
            registration_deadline=datetime.combine(today, time(8, 30)),
            cancellation_deadline=datetime.combine(today - timedelta(days=1), time(9, 0)),
        ),
        Match(
            title="Partida Terradillos — 30 agosto",
            slug="partida-terradillos-30-agosto-2026",
            type="STANDARD",
            description="La jornada habitual de Iberian Ops Project: recepción tranquila, equipos por uniformidad y tres modos dinámicos para todos los niveles.",
            short_description="Tres modos, dos equipos y una mañana de airsoft en Terradillos 2.0.",
            game_field_id=field.id,
            date=date(2026, 8, 30),
            start_time=time(9, 0),
            expected_end_time=time(14, 0),
            capacity=60,
            price=Decimal("10.00"),
            status="REGISTRATION_OPEN",
            cover_image="/images/hero-squad.png",
            registration_deadline=datetime(2026, 8, 29, 22, 0),
            cancellation_deadline=datetime(2026, 8, 29, 9, 0),
        ),
        Match(
            title="Partida Terradillos — 13 septiembre",
            slug="partida-terradillos-13-septiembre-2026",
            type="STANDARD",
            description="Partida estándar abierta a todos los niveles, con rotación de modos y equipos por uniformidad.",
            short_description="Colina, bandera y la mejor forma de empezar el domingo.",
            game_field_id=field.id,
            date=date(2026, 9, 13),
            start_time=time(9, 0),
            expected_end_time=time(14, 0),
            capacity=60,
            price=Decimal("10.00"),
            status="REGISTRATION_OPEN",
            cover_image="/images/event-op-beach.png",
            registration_deadline=datetime(2026, 9, 12, 22, 0),
            cancellation_deadline=datetime(2026, 9, 12, 9, 0),
        ),
        Match(
            title="Operation Broken Signal",
            slug="operation-broken-signal",
            type="SCRIPTED",
            description="Una jornada narrativa accesible: dos equipos reconstruyen una red de comunicaciones averiada mientras completan objetivos encadenados.",
            short_description="Una historia ligera, objetivos claros y una jornada completa de juego organizado.",
            story="Una tormenta ha inutilizado los repetidores del valle. Los equipos deberán localizar módulos, reparar enlaces y mantener abierta la señal.",
            briefing="Recepción a las 08:30, briefing conjunto a las 09:00 y tres fases de juego con descansos entre ellas.",
            objectives="Localizar los módulos, activar dos repetidores y mantener el enlace final durante veinte minutos.",
            specific_rules="Los módulos son elementos de juego y deben transportarse con las dos manos. No se requiere equipamiento MilSim.",
            game_field_id=field.id,
            date=date(2026, 10, 4),
            start_time=time(9, 0),
            expected_end_time=time(15, 0),
            capacity=72,
            price=Decimal("15.00"),
            status="REGISTRATION_OPEN",
            cover_image="/images/event-black-ridge.png",
            registration_deadline=datetime(2026, 10, 3, 22, 0),
            cancellation_deadline=datetime(2026, 10, 3, 9, 0),
        ),
    ]
    session.add_all(match_rows)
    await session.flush()

    await session.flush()
    mode_orders = {
        match_rows[0].id: [0, 1, 2],
        match_rows[1].id: [0, 1, 2],
        match_rows[2].id: [0, 3, 4],
        match_rows[3].id: [0, 6, 7],
    }
    for match_id, indexes in mode_orders.items():
        session.add_all(
            [
                MatchGameMode(match_id=match_id, game_mode_id=modes[index].id, order=order + 1)
                for order, index in enumerate(indexes)
            ]
        )
    for match in match_rows:
        for team in (red, arid):
            for role, limit in (("APOYO", 2), ("DMR", 2), ("SNIPER", 1)):
                session.add(
                    MatchRoleQuota(match_id=match.id, team_id=team.id, role=role, limit=limit)
                )

    # La jornada de hoy queda lista para probar check-in, cobros, alquiler e incidencias.
    for index, user in enumerate(demo_users[:51]):
        team = red if index % 2 == 0 else arid
        role = ["FUSILERO", "FUSILERO", "APOYO", "DMR", "SNIPER"][index % 5]
        registration = Registration(
            user_id=user.id,
            match_id=match_rows[0].id,
            camouflage_id=camouflages[index % len(camouflages)].id,
            team_id=team.id,
            role=role,
            replica_id=ghost_replica.id if index == 0 else None,
            status="PRESENT" if index < 8 else "REGISTERED",
            payment_status="PAID_CASH" if index < 6 else "PENDING",
            rental_status="PENDING" if index in {3, 9, 15} else "NO",
            checked_in_at=datetime.now().replace(second=0, microsecond=0) if index < 8 else None,
            paid_at=datetime.now().replace(second=0, microsecond=0) if index < 6 else None,
            marked_paid_by=demo_users[2].id if index < 6 else None,
        )
        session.add(registration)
        await session.flush()
        if index in {3, 9, 15}:
            session.add(
                RentalRequest(
                    registration_id=registration.id,
                    platform_id=rental_platforms[index % 4].id,
                    status="PENDING_VALIDATION",
                )
            )

    # 47 inscritos de muestra en la partida principal; Ghost puede completar el flujo de alta.
    for index, user in enumerate(demo_users[3:50]):
        team = red if index % 2 == 0 else arid
        role = "APOYO" if index in {0, 1} else "DMR" if index in {2, 3} else "FUSILERO"
        session.add(
            Registration(
                user_id=user.id,
                match_id=match_rows[1].id,
                camouflage_id=camouflages[index % len(camouflages)].id,
                team_id=team.id,
                role=role,
            )
        )

    late_user = demo_users[-2]
    no_show_user = demo_users[-1]
    session.add_all(
        [
            AttendanceIncident(
                user_id=late_user.id,
                match_id=match_rows[0].id,
                type="LATE_CANCELLATION",
                notes="Cancelación recibida fuera de plazo.",
            ),
            AttendanceIncident(
                user_id=no_show_user.id,
                match_id=match_rows[0].id,
                type="NO_SHOW",
                notes="Ausencia registrada por la organización.",
            ),
        ]
    )
    await session.commit()
    await enrich_demo(session)


async def enrich_demo(session: AsyncSession) -> None:
    """Idempotently extend both fresh and already-running demo databases."""
    teams = list((await session.scalars(select(Team).order_by(Team.id))).all())
    if len(teams) < 2:
        return
    woodland = next((team for team in teams if team.slug in {"rojo", "boscoso"}), teams[0])
    arid = next((team for team in teams if team.id != woodland.id), teams[1])
    woodland.name = "Bando Boscoso"
    woodland.slug = "boscoso"
    woodland.description = "Uniformidades boscosas, verdes, oscuras y de predominio vegetal."
    woodland.color = "#87936b"
    arid.name = "Bando Árido"
    arid.slug = "arido"
    arid.description = "Uniformidades claras, arena, coyote y patrones de terreno seco."
    arid.color = "#d5bd8d"

    camouflage_seed = {
        "BOSCOSO": [
            "Woodland",
            "Multicam Tropic",
            "Multicam Black",
            "MARPAT WL",
            "AOR2",
            "Tiger Stripe",
            "A-TACS FG",
            "Pixelado WL",
            "Flecktarn",
            "M98",
            "SS-Leto",
            "DPM WL",
            "Night Desert",
            "M90",
            "DCP",
            "Ranger Green",
            "Navy Blue",
        ],
        "ARIDO": [
            "Multicam",
            "Multicam Arid",
            "Chocolate Chip",
            "MARPAT DS",
            "AOR1",
            "Tiger Stripe DS",
            "A-TACS AU",
            "Pixelado DS",
            "Flecktarn DS",
            "M03",
            "MTP",
            "DPM DS",
            "D3C",
            "UCP",
            "Daguet",
            "M90 DS",
            "DCP DS",
            "Tan/Coyote",
            "Gris",
        ],
    }
    existing_camouflages = {
        row.name: row for row in (await session.scalars(select(Camouflage))).all()
    }
    for side, names in camouflage_seed.items():
        team = woodland if side == "BOSCOSO" else arid
        for name in names:
            camouflage = existing_camouflages.get(name)
            if camouflage is None:
                camouflage = Camouflage(
                    name=name,
                    family="WOODLAND" if side == "BOSCOSO" else "ARID",
                    side=side,
                    recommended_team_id=team.id,
                    description=(
                        "Patrón reconocido por la Camopedia para el Bando Boscoso."
                        if side == "BOSCOSO"
                        else "Patrón reconocido por la Camopedia para el Bando Árido."
                    ),
                    active=True,
                )
                session.add(camouflage)
                existing_camouflages[name] = camouflage
            else:
                camouflage.side = side
                camouflage.recommended_team_id = team.id
                camouflage.active = True
    for camouflage in existing_camouflages.values():
        if camouflage.name not in camouflage_seed["BOSCOSO"] + camouflage_seed["ARIDO"]:
            camouflage.active = False

    rule_seed = [
        ("SECUNDARIA", "Secundaria", "0.84", 0, "Semiautomático", False, False, False, ""),
        (
            "FUSILERO",
            "Fusilero / Asalto",
            "1.14",
            5,
            "Semiautomático",
            False,
            False,
            False,
            "Rol estándar para la mayoría de réplicas.",
        ),
        (
            "APOYO",
            "Apoyo",
            "1.49",
            15,
            "Según configuración de partida",
            True,
            False,
            False,
            "Secundaria obligatoria.",
        ),
        (
            "DMR",
            "DMR",
            "1.88",
            20,
            "Semiautomático",
            True,
            True,
            True,
            "Secundaria, óptica de aumentos y bípode obligatorios.",
        ),
        (
            "SNIPER",
            "Sniper",
            "2.81",
            30,
            "Cerrojo",
            True,
            False,
            False,
            "Secundaria obligatoria.",
        ),
    ]
    existing_rules = {row.role: row for row in (await session.scalars(select(RoleRule))).all()}
    for role, label, joules, distance, fire_mode, secondary, optic, bipod, notes in rule_seed:
        rule = existing_rules.get(role)
        if rule is None:
            session.add(
                RoleRule(
                    role=role,
                    label=label,
                    max_joules=Decimal(joules),
                    minimum_distance_m=distance,
                    fire_mode=fire_mode,
                    secondary_required=secondary,
                    optic_required=optic,
                    bipod_required=bipod,
                    notes=notes,
                )
            )
        else:
            rule.label = label
            rule.max_joules = Decimal(joules)
            rule.minimum_distance_m = distance
            rule.fire_mode = fire_mode
            rule.secondary_required = secondary
            rule.optic_required = optic
            rule.bipod_required = bipod
            rule.notes = notes

    rentals = list(
        (await session.scalars(select(RentalPlatform).order_by(RentalPlatform.id))).all()
    )
    pack_contents = (
        "Réplica|Correa|4 cargadores Mid-Cap|Batería LiPo 11,1 V|1000 BBs|Tico-tico|"
        "Chest rig|Pañuelo rojo|Gafas|Máscara de rejilla"
    )
    if rentals:
        rentals[0].name = "Pack #1 — Fusilero · Plataforma M4"
        rentals[0].description = "Pack completo de iniciación basado en plataforma M4."
        rentals[0].contents = pack_contents
        rentals[0].configuration_complete = True
    if len(rentals) > 1:
        rentals[1].name = "Pack #2 — Fusilero · Plataforma AK"
        rentals[1].description = "Contenido equivalente adaptado a plataforma AK."
        rentals[1].contents = pack_contents
        rentals[1].configuration_complete = True
    for index, rental in enumerate(rentals[2:], start=3):
        rental.name = f"Plataforma {index}"
        rental.description = "Pendiente de configuración por la organización."
        rental.contents = ""
        rental.configuration_complete = False

    matches = list((await session.scalars(select(Match))).all())
    for match in matches:
        match.field_open_time = time(8, 30)
        match.chrono_start_time = time(9, 15)
        match.briefing_time = time(9, 45)
        if match.start_time < time(9, 30):
            match.start_time = time(10, 0)
        match.phases = match.phases or ""
        match.documents = match.documents or ""

    await session.flush()
    users = list((await session.scalars(select(User).order_by(User.id))).all())
    field = await session.scalar(select(GameField).order_by(GameField.id))
    modes = {row.name: row for row in (await session.scalars(select(GameMode))).all()}
    if not users or field is None:
        await session.commit()
        return
    boscoso_camos = [
        row for row in existing_camouflages.values() if row.recommended_team_id == woodland.id
    ]
    arido_camos = [
        row for row in existing_camouflages.values() if row.recommended_team_id == arid.id
    ]
    await session.flush()

    finished = await session.scalar(
        select(Match).where(Match.slug == "partida-terradillos-jornada-anterior")
    )
    if finished is None:
        previous_date = date.today() - timedelta(days=21)
        finished = Match(
            title="Partida Terradillos — Jornada anterior",
            slug="partida-terradillos-jornada-anterior",
            type="STANDARD",
            description="Una jornada equilibrada de rotación rápida y objetivos claros.",
            short_description="La jornada que sirve como muestra del ciclo completo IOP.",
            game_field_id=field.id,
            date=previous_date,
            field_open_time=time(8, 30),
            chrono_start_time=time(9, 15),
            briefing_time=time(9, 45),
            start_time=time(10, 0),
            expected_end_time=time(14, 0),
            capacity=40,
            price=Decimal("10.00"),
            status="FINISHED",
            cover_image="/images/event-op-beach.png",
            registration_deadline=datetime.combine(previous_date - timedelta(days=1), time(22)),
            cancellation_deadline=datetime.combine(previous_date - timedelta(days=1), time(9)),
            aar_summary="Una mañana de buen ritmo, objetivos comprendidos y mejora visible en los tiempos de recepción y crono.",
            aar_result="Bando Boscoso 2 · Bando Árido 1",
            aar_published=True,
        )
        session.add(finished)
        await session.flush()
        for order, name in enumerate(("Mata Mata", "Baja Confirmada", "Demolición"), start=1):
            session.add(
                MatchGameMode(match_id=finished.id, game_mode_id=modes[name].id, order=order)
            )
        for team in (woodland, arid):
            for role, limit in (("APOYO", 2), ("DMR", 2), ("SNIPER", 1)):
                session.add(
                    MatchRoleQuota(match_id=finished.id, team_id=team.id, role=role, limit=limit)
                )
        comments = [
            "El briefing fue muy claro y empezamos a tiempo.",
            "Me gustó la rotación de objetivos.",
            "Añadiría una señal más visible en la zona de respawn.",
            "Buen equilibrio entre ambos bandos.",
        ]
        for index, user in enumerate(users[:30]):
            team = woodland if index % 2 == 0 else arid
            camo_rows = boscoso_camos if team.id == woodland.id else arido_camos
            registration = Registration(
                user_id=user.id,
                match_id=finished.id,
                camouflage_id=camo_rows[index % len(camo_rows)].id,
                team_id=team.id,
                role="FUSILERO" if index % 5 else "APOYO",
                status="PRESENT" if index < 27 else "NO_SHOW",
                payment_status="PAID_CASH" if index < 27 else "PENDING",
            )
            session.add(registration)
            if 0 < index < 23:
                session.add(
                    MatchFeedback(
                        match_id=finished.id,
                        user_id=user.id,
                        rating=5 if index % 4 else 4,
                        objectives_clear="YES" if index % 5 else "PARTLY",
                        balanced=index % 7 != 0,
                        organization="YES" if index % 6 else "REGULAR",
                        would_return=index != 10,
                        comment=comments[index % len(comments)] if index < 10 else "",
                    )
                )
        session.add(
            Gallery(
                match_id=finished.id,
                title="Terradillos — Jornada anterior",
                cover_image="/images/event-op-beach.png",
                external_url="https://photos.google.com/",
            )
        )

    full_match = await session.scalar(
        select(Match).where(Match.slug == "jornada-lista-espera-demo")
    )
    if full_match is None:
        full_date = date.today() + timedelta(days=33)
        full_match = Match(
            title="Partida Terradillos — Lista de espera demo",
            slug="jornada-lista-espera-demo",
            type="STANDARD",
            description="Jornada completa preparada para demostrar la liberación automática de plazas.",
            short_description="Partida completa con lista de espera activa.",
            game_field_id=field.id,
            date=full_date,
            field_open_time=time(8, 30),
            chrono_start_time=time(9, 15),
            briefing_time=time(9, 45),
            start_time=time(10, 0),
            expected_end_time=time(14, 0),
            capacity=30,
            price=Decimal("10.00"),
            status="FULL",
            cover_image="/images/hero-squad.png",
            registration_deadline=datetime.combine(full_date - timedelta(days=1), time(22)),
            cancellation_deadline=datetime.combine(full_date - timedelta(days=1), time(9)),
        )
        session.add(full_match)
        await session.flush()
        for order, name in enumerate(
            ("Mata Mata", "Colina Hamburguesa", "Captura la Bandera"), start=1
        ):
            session.add(
                MatchGameMode(match_id=full_match.id, game_mode_id=modes[name].id, order=order)
            )
        for team in (woodland, arid):
            for role, limit in (("APOYO", 2), ("DMR", 2), ("SNIPER", 1)):
                session.add(
                    MatchRoleQuota(match_id=full_match.id, team_id=team.id, role=role, limit=limit)
                )
        for index, user in enumerate(users[:30]):
            team = woodland if index % 2 == 0 else arid
            camo_rows = boscoso_camos if team.id == woodland.id else arido_camos
            session.add(
                Registration(
                    user_id=user.id,
                    match_id=full_match.id,
                    camouflage_id=camo_rows[index % len(camo_rows)].id,
                    team_id=team.id,
                    role="FUSILERO",
                )
            )
        waiting_user = users[30]
        session.add(
            WaitlistEntry(
                user_id=waiting_user.id,
                match_id=full_match.id,
                camouflage_id=boscoso_camos[0].id,
                team_id=woodland.id,
                role="FUSILERO",
                rental_needed=False,
                status="WAITING",
            )
        )

    scripted = await session.scalar(select(Match).where(Match.slug == "operation-broken-signal"))
    if scripted:
        scripted.field_open_time = time(8, 30)
        scripted.chrono_start_time = time(9, 15)
        scripted.briefing_time = time(9, 45)
        scripted.start_time = time(10, 0)
        scripted.phases = "Fase 1 · Localización|Fase 2 · Reactivación|Fase 3 · Mantener el enlace"
        scripted.documents = "Mapa de sectores|Protocolo de comunicaciones"
        scripted.aar_published = False
        scripted_registrations = list(
            (
                await session.scalars(
                    select(Registration)
                    .where(Registration.match_id == scripted.id)
                    .order_by(Registration.id)
                )
            ).all()
        )
        if not scripted_registrations:
            for index, user in enumerate(users[:27]):
                team = woodland if index % 2 == 0 else arid
                camo_rows = boscoso_camos if team.id == woodland.id else arido_camos
                registration = Registration(
                    user_id=user.id,
                    match_id=scripted.id,
                    camouflage_id=camo_rows[index % len(camo_rows)].id,
                    team_id=team.id,
                    role=("DMR" if index == 0 else "APOYO" if index % 8 == 0 else "FUSILERO"),
                    replica_id=(
                        await session.scalar(
                            select(Replica.id).where(Replica.user_id == user.id).limit(1)
                        )
                    ),
                )
                session.add(registration)
                scripted_registrations.append(registration)
            await session.flush()
        squads = list(
            (await session.scalars(select(Squad).where(Squad.match_id == scripted.id))).all()
        )
        if not squads:
            for team in (woodland, arid):
                team_users = [row for row in scripted_registrations if row.team_id == team.id]
                for index, name in enumerate(("Alfa", "Bravo", "Charlie")):
                    squad = Squad(
                        match_id=scripted.id,
                        side_id=team.id,
                        name=f"Escuadra {name}",
                        leader_user_id=team_users[index].user_id
                        if len(team_users) > index
                        else None,
                    )
                    session.add(squad)
                    squads.append(squad)
            await session.flush()
        for index, registration in enumerate(scripted_registrations):
            matching = [squad for squad in squads if squad.side_id == registration.team_id]
            registration.squad_id = matching[index % len(matching)].id
        if not await session.scalar(
            select(func.count(MatchObjective.id)).where(MatchObjective.match_id == scripted.id)
        ):
            session.add_all(
                [
                    MatchObjective(
                        match_id=scripted.id,
                        side_id=woodland.id,
                        title="Defender Colina Hamburguesa",
                        description="Mantener el sector y evitar que el bando contrario controle la posición.",
                        status="ACTIVE",
                        order=1,
                    ),
                    MatchObjective(
                        match_id=scripted.id,
                        side_id=arid.id,
                        title="Recuperar el módulo de enlace",
                        description="Localizar el módulo, asegurar el corredor y trasladarlo al repetidor.",
                        status="PENDING",
                        order=1,
                    ),
                    MatchObjective(
                        match_id=scripted.id,
                        title="Mantener la señal",
                        description="Objetivo final conjunto de la tercera fase de la operación.",
                        status="PENDING",
                        order=2,
                    ),
                ]
            )
        if not await session.scalar(
            select(func.count(BriefingAcknowledgement.id)).where(
                BriefingAcknowledgement.match_id == scripted.id
            )
        ):
            for registration in scripted_registrations[1:24]:
                session.add(
                    BriefingAcknowledgement(match_id=scripted.id, user_id=registration.user_id)
                )

    today_match = await session.scalar(
        select(Match).where(Match.date == date.today()).order_by(Match.id)
    )
    if today_match and not await session.scalar(
        select(func.count(ChronoCheck.id)).where(ChronoCheck.match_id == today_match.id)
    ):
        today_registrations = list(
            (
                await session.scalars(
                    select(Registration)
                    .where(Registration.match_id == today_match.id)
                    .order_by(Registration.id)
                    .limit(39)
                )
            ).all()
        )
        checker = next((user for user in users if user.role in {"ADMIN", "ORGANIZER"}), users[0])
        allowed = {"FUSILERO": "1.09", "APOYO": "1.42", "DMR": "1.82", "SNIPER": "2.72"}
        for index, registration in enumerate(today_registrations):
            session.add(
                ChronoCheck(
                    match_id=today_match.id,
                    user_id=registration.user_id,
                    replica_id=registration.replica_id,
                    role=registration.role,
                    measured_joules=Decimal(allowed.get(registration.role, "1.09")),
                    measured_fps=330 + index % 22,
                    bb_weight=Decimal("0.28"),
                    status="REVIEW" if index == 8 else "PASS",
                    checked_by=checker.id,
                )
            )

    await session.commit()
