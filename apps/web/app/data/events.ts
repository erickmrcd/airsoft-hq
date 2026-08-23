export type EventStatus = 'open' | 'last' | 'full' | 'soon'

export interface OpsEvent {
  slug: string
  title: string
  subtitle: string
  date: string
  shortDate: string
  location: string
  price: number
  spots: number
  capacity: number
  status: EventStatus
  statusLabel: string
  level: string
  mode: string
  image: string
  description: string
  tags: string[]
  featured?: boolean
}

export const events: OpsEvent[] = [
  {
    slug: 'operacion-black-ridge',
    title: 'Operación Black Ridge',
    subtitle: 'Control de altura · Episodio I',
    date: '19 octubre 2026',
    shortDate: '19 OCT',
    location: 'Sierra del Maigmó, Alicante',
    price: 32,
    spots: 18,
    capacity: 96,
    status: 'last',
    statusLabel: 'Últimas plazas',
    level: 'Intermedio',
    mode: 'Milsim 8 h',
    image: '/images/event-black-ridge.png',
    description: 'Dos fuerzas compiten por la red de comunicaciones que domina el corredor norte.',
    tags: ['Milsim', 'Facciones', 'Objetivos'],
    featured: true,
  },
  {
    slug: 'op-beach',
    title: 'OP: Beach',
    subtitle: 'Incursión litoral · Edición III',
    date: '8 noviembre 2026',
    shortDate: '08 NOV',
    location: 'Campo IOP Costa, Alicante',
    price: 24,
    spots: 47,
    capacity: 120,
    status: 'open',
    statusLabel: 'Inscripción abierta',
    level: 'Todos los niveles',
    mode: 'Operación 6 h',
    image: '/images/event-op-beach.png',
    description: 'Una operación dinámica entre barrancos costeros, puestos avanzados y rutas de extracción.',
    tags: ['Operación', 'Costa', 'Escuadras'],
  },
  {
    slug: 'nightfall-ops',
    title: 'Nightfall Ops',
    subtitle: 'Protocolo de oscuridad',
    date: '28 noviembre 2026',
    shortDate: '28 NOV',
    location: 'Campo IOP Norte, Alicante',
    price: 28,
    spots: 0,
    capacity: 64,
    status: 'soon',
    statusLabel: 'Próximamente',
    level: 'Avanzado',
    mode: 'Nocturna 5 h',
    image: '/images/hero-squad.png',
    description: 'Navegación, comunicación y objetivos de baja firma durante una noche sin iluminación.',
    tags: ['Nocturna', 'Navegación', 'Radio'],
  },
  {
    slug: 'silent-echo',
    title: 'Silent Echo',
    subtitle: 'Reconocimiento y extracción',
    date: '13 diciembre 2026',
    shortDate: '13 DIC',
    location: 'La Cantera, Murcia',
    price: 30,
    spots: 0,
    capacity: 72,
    status: 'full',
    statusLabel: 'Completa',
    level: 'Intermedio',
    mode: 'Táctica 7 h',
    image: '/images/event-black-ridge.png',
    description: 'Equipos compactos operan con información limitada para localizar y extraer un activo.',
    tags: ['Recon', 'CQB', 'Escuadras'],
  },
  {
    slug: 'red-sands',
    title: 'Red Sands',
    subtitle: 'Conflicto en el corredor seco',
    date: '17 enero 2027',
    shortDate: '17 ENE',
    location: 'Sector Levante, Almería',
    price: 36,
    spots: 84,
    capacity: 140,
    status: 'open',
    statusLabel: 'Inscripción abierta',
    level: 'Intermedio',
    mode: 'Milsim 10 h',
    image: '/images/event-op-beach.png',
    description: 'Una campaña de gran formato con logística, recursos limitados y cadena de mando.',
    tags: ['Milsim', 'Logística', 'Campaña'],
  },
  {
    slug: 'sunday-ops',
    title: 'Sunday Ops',
    subtitle: 'Sesión abierta de comunidad',
    date: '31 enero 2027',
    shortDate: '31 ENE',
    location: 'Campo IOP, Alicante',
    price: 18,
    spots: 56,
    capacity: 80,
    status: 'open',
    statusLabel: 'Inscripción abierta',
    level: 'Iniciación',
    mode: 'Partida 4 h',
    image: '/images/hero-squad.png',
    description: 'Formato accesible para conocer la comunidad, probar dinámicas y formar escuadras.',
    tags: ['Iniciación', 'Comunidad', 'Alquiler'],
  },
]

export const getEventBySlug = (slug: string): OpsEvent | undefined =>
  events.find(event => event.slug === slug)
