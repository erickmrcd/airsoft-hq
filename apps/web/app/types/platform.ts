export type UserRole = 'PLAYER' | 'ORGANIZER' | 'ADMIN'
export type MatchType = 'STANDARD' | 'SCRIPTED'
export type MatchStatus = 'DRAFT' | 'PUBLISHED' | 'REGISTRATION_OPEN' | 'FULL' | 'FINISHED' | 'CANCELLED'
export type AttendanceStatus = 'REGISTERED' | 'CANCELLED_ON_TIME' | 'LATE_CANCELLATION' | 'PRESENT' | 'NO_SHOW'
export type PaymentStatus = 'PENDING' | 'PAID_CASH'
export type RentalStatus = 'NO' | 'PENDING' | 'VALIDATED' | 'DELIVERED' | 'RETURNED'

export interface User {
  id: number
  email: string
  alias: string
  callsign: string
  first_name: string
  last_name: string
  phone: string
  role: UserRole
  games_played: number
  replica_count?: number
  incident_count?: number
  usual_team_id?: number | null
  usual_camouflage_id?: number | null
  marketing_consent?: boolean
  email_verified?: boolean
  is_active?: boolean
}

export interface Team { id: number, name: string, slug: string, description?: string, color?: string }
export interface GameMode { id: number, name: string, description: string, rules: string, order: number }
export interface RoleQuota { team_id: number, role: string, limit: number, used: number, available: number }
export interface GameField {
  id: number
  name: string
  slug: string
  description: string
  locality: string
  province: string
  postal_code: string
  latitude: number
  longitude: number
  google_maps_url: string
  image_url: string | null
  active: boolean
  location: string
  coordinates: string | null
  arrival_instructions: string
  specific_rules: string
  external_location_url: string | null
}

export interface Match {
  id: number
  title: string
  slug: string
  type: MatchType
  description: string
  short_description: string
  story: string | null
  briefing: string | null
  objectives: string | null
  specific_rules: string | null
  date: string
  start_time: string
  expected_end_time: string
  capacity: number
  registered: number
  available: number
  price: number
  status: MatchStatus
  cover_image: string | null
  registration_deadline: string
  cancellation_deadline: string
  field: GameField
  modes: GameMode[]
  teams: Team[]
  role_quotas: RoleQuota[]
}

export interface Camouflage {
  id: number
  name: string
  family: string
  description: string
  image_url: string | null
  recommended_team: Team
}

export interface Replica {
  id: number
  nickname: string | null
  manufacturer: string | null
  model: string
  platform: string
  replica_type: string
  category: string
  power_fps: number | null
  power_joules: number | null
  primary: boolean
  image_url: string | null
  notes: string
  created_at: string
}

export interface RentalPlatform {
  id: number
  name: string
  description: string
  image_url: string | null
  units_available: number
  status: string
  notes: string
}

export interface Incident { id: number, type: string, notes: string, created_at: string }
export interface AuditEntry { id: number, action: string, detail: string, actor_email: string, created_at: string }

export interface Registration {
  id: number
  match_id: number
  match: { id: number, title: string, slug: string, date: string, start_time: string, price: number, field_name: string, field_locality: string, google_maps_url: string | null, arrival_instructions: string | null, cancellation_deadline: string }
  user?: User
  team: Team
  camouflage: { id: number, name: string }
  role: string
  replica: Replica | null
  status: AttendanceStatus
  payment_status: PaymentStatus
  rental_status: RentalStatus
  rental: { id: number, status: string, platform: { id: number, name: string }, notes: string } | null
  total: number
  checked_in_at: string | null
  paid_at: string | null
  notes: string
  incidents: Incident[]
  audit: AuditEntry[]
}

export interface CheckinStats {
  total: number
  present: number
  pending_arrival: number
  paid: number
  pending_payment: number
  rentals_pending: number
  no_shows: number
}
