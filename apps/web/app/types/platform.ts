export type UserRole = 'PLAYER' | 'ORGANIZER' | 'ADMIN'
export type MatchType = 'STANDARD' | 'SCRIPTED'
export type MatchStatus = 'DRAFT' | 'PUBLISHED' | 'REGISTRATION_OPEN' | 'FULL' | 'FINISHED' | 'CANCELLED'
export type AttendanceStatus = 'REGISTERED' | 'CANCELLED_ON_TIME' | 'LATE_CANCELLATION' | 'PRESENT' | 'NO_SHOW'
export type PaymentStatus = 'PENDING' | 'PAID_CASH'
export type RentalStatus = 'NO' | 'PENDING' | 'APPROVED' | 'VALIDATED' | 'DELIVERED' | 'RETURNED'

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
  created_at: string
  replica_count?: number
  incident_count?: number
  usual_team_id?: number | null
  usual_camouflage_id?: number | null
  marketing_consent?: boolean
  email_verified?: boolean
  is_active?: boolean
  first_game?: boolean | null
  onboarding_completed_at?: string | null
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
  field_open_time: string
  chrono_start_time: string
  briefing_time: string
  expected_end_time: string
  capacity: number
  registered: number
  available: number
  price: number
  status: MatchStatus
  cover_image: string | null
  registration_deadline: string
  cancellation_deadline: string
  phases: string
  documents: string
  aar_published: boolean
  field: GameField
  modes: GameMode[]
  teams: Team[]
  role_quotas: RoleQuota[]
}

export interface Camouflage {
  id: number
  name: string
  family: string
  side: 'BOSCOSO' | 'ARIDO'
  description: string
  image_url: string | null
  recommended_team: Team
  active: boolean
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
  contents: string[]
  configuration_complete: boolean
}

export interface Incident { id: number, type: string, notes: string, created_at: string }
export interface AuditEntry { id: number, action: string, detail: string, actor_email: string, created_at: string }

export interface Registration {
  id: number
  match_id: number
  match: { id: number, title: string, slug: string, date: string, type: MatchType, status: MatchStatus, start_time: string, field_open_time: string, chrono_start_time: string, briefing_time: string, expected_end_time: string, price: number, briefing: string | null, story: string | null, specific_rules: string | null, documents: string, field_name: string, field_locality: string, google_maps_url: string | null, arrival_instructions: string | null, cancellation_deadline: string }
  user?: User
  team: Team
  camouflage: { id: number, name: string }
  role: string
  squad: { id: number, name: string, leader: User | null } | null
  objectives: Array<{ id: number, title: string, description: string, status: string, order: number }>
  briefing_read_at: string | null
  feedback_submitted: boolean
  chrono: ChronoCheck | null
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
  chrono_completed: number
  chrono_pending: number
}

export interface RoleRule {
  id: number
  role: string
  label: string
  max_joules: number
  minimum_distance_m: number
  fire_mode: string
  secondary_required: boolean
  optic_required: boolean
  bipod_required: boolean
  notes: string
}

export interface ChronoCheck {
  id: number
  role: string
  measured_joules: number
  measured_fps: number | null
  bb_weight: number | null
  max_joules?: number
  minimum_distance_m?: number
  status: 'PASS' | 'FAIL' | 'REVIEW'
  checked_at: string
}

export interface WaitlistEntry {
  id: number
  match_id: number
  match_title: string
  match_slug: string
  match_date: string | null
  status: 'WAITING' | 'PROMOTED' | 'CANCELLED'
  position: number | null
  promoted_registration_id: number | null
  created_at: string
}

export interface DemoNotification { id: number, kind: string, title: string, body: string, read_at: string | null, created_at: string }
export interface Gallery { id: number, title: string, cover_image: string | null, external_url: string, match: { title: string, slug: string, date: string } | null }
