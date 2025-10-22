/**
 * Bot Status Types
 * Type definitions matching the backend API responses
 */

export interface BotStatus {
  id: number;
  is_active: boolean;
  last_toggled_at: string | null;
  updated_at: string;
}

export interface BotStatusUpdate {
  is_active: boolean;
}

export interface HealthStatus {
  status: string;
  database?: string;
  service?: string;
  timestamp: string;
}

export interface AlphaStatus {
  id: number;
  service_name: string;
  is_healthy: boolean;
  last_health_check: string;
  updated_at: string;
}

export interface ServiceStatus {
  name: string;
  status: 'healthy' | 'unhealthy' | 'checking' | 'unknown';
  message?: string;
}
