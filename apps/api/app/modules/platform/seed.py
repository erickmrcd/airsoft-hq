from __future__ import annotations

from datetime import date, datetime, time, timedelta
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.platform.models import (
    AttendanceIncident,
    Camouflage,
    GameField,
    GameMode,
    Match,
    MatchGameMode,
    MatchRoleQuota,
    Registration,
    RentalPlatform,
    RentalRequest,
    Replica,
    Team,
    User,
)
from app.modules.platform.security import hash_password

DEMO_PASSWORD = "IopDemo2026!"


async def seed_demo(session: AsyncSession) -> None:
    if await session.scalar(select(func.count(User.id))):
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
