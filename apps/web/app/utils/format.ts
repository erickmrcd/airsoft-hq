export function formatDate(value: string, options: Intl.DateTimeFormatOptions = { day: 'numeric', month: 'long', year: 'numeric' }) {
  return new Intl.DateTimeFormat('es-ES', options).format(new Date(`${value}T12:00:00`))
}

export function formatMoney(value: number) {
  return new Intl.NumberFormat('es-ES', { style: 'currency', currency: 'EUR', minimumFractionDigits: 0 }).format(value)
}

export const roleLabel = (value: string) => value === 'APOYO' ? 'Apoyo' : value === 'FUSILERO' ? 'Fusilero' : value

export const statusLabel = (value: string) => ({
  REGISTERED: 'Inscripción confirmada',
  PRESENT: 'Presente',
  NO_SHOW: 'No presentado',
  CANCELLED_ON_TIME: 'Cancelada a tiempo',
  LATE_CANCELLATION: 'Cancelación tardía',
  PENDING: 'Pendiente',
  PAID_CASH: 'Pagado en efectivo',
  VALIDATED: 'Validado',
  APPROVED: 'Aprobado',
  DELIVERED: 'Entregado',
  RETURNED: 'Devuelto',
  NO: 'No necesita alquiler',
}[value] || value)
