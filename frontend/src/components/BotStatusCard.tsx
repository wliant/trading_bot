'use client';

import { BotStatus } from '@/types/bot';
import { useEffect, useState } from 'react';

interface BotStatusCardProps {
  status: BotStatus | null;
  loading: boolean;
  error: string | null;
}

export default function BotStatusCard({ status, loading, error }: BotStatusCardProps) {
  const [lastToggled, setLastToggled] = useState<string>('Never');

  useEffect(() => {
    if (status?.last_toggled_at) {
      const date = new Date(status.last_toggled_at);
      setLastToggled(date.toLocaleString());
    } else {
      setLastToggled('Never');
    }
  }, [status?.last_toggled_at]);

  if (loading) {
    return (
      <div className="flex items-center justify-between p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
        <div>
          <p className="text-gray-700 dark:text-gray-200 font-medium">Trading Bot Status</p>
          <p className="text-sm text-gray-500 dark:text-gray-400">Loading...</p>
        </div>
        <div className="px-3 py-1 bg-gray-100 text-gray-800 dark:bg-gray-600 dark:text-gray-200 rounded-full text-sm font-semibold animate-pulse">
          Checking...
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex items-center justify-between p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
        <div>
          <p className="text-gray-700 dark:text-gray-200 font-medium">Trading Bot Status</p>
          <p className="text-sm text-red-500 dark:text-red-400">Error: {error}</p>
        </div>
        <div className="px-3 py-1 bg-red-100 text-red-800 dark:bg-red-900 dark:text-red-200 rounded-full text-sm font-semibold">
          Error
        </div>
      </div>
    );
  }

  const isActive = status?.is_active ?? false;
  const statusText = isActive ? 'Active' : 'Inactive';
  const statusColor = isActive
    ? 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200'
    : 'bg-gray-100 text-gray-800 dark:bg-gray-600 dark:text-gray-200';

  return (
    <div className="flex items-center justify-between p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
      <div>
        <p className="text-gray-700 dark:text-gray-200 font-medium">Trading Bot Status</p>
        <p className="text-sm text-gray-500 dark:text-gray-400">
          Last toggled: {lastToggled}
        </p>
      </div>
      <div className={`px-3 py-1 ${statusColor} rounded-full text-sm font-semibold`}>
        {statusText}
      </div>
    </div>
  );
}
