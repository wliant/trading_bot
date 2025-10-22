'use client';

import { useEffect, useState } from 'react';
import { BotStatus, ServiceStatus } from '@/types/bot';
import { healthApi, botApi, ApiError } from '@/lib/api/backend';
import BotStatusCard from '@/components/BotStatusCard';
import BotToggleButton from '@/components/BotToggleButton';

export default function Home() {
  const [botStatus, setBotStatus] = useState<BotStatus | null>(null);
  const [botLoading, setBotLoading] = useState(true);
  const [botError, setBotError] = useState<string | null>(null);

  const [backendStatus, setBackendStatus] = useState<ServiceStatus>({
    name: 'Backend API',
    status: 'checking',
  });

  const [alphasStatus, setAlphasStatus] = useState<ServiceStatus>({
    name: 'Bot Alphas',
    status: 'checking',
  });

  // Fetch bot status
  const fetchBotStatus = async () => {
    try {
      setBotLoading(true);
      setBotError(null);
      const status = await botApi.getStatus();
      setBotStatus(status);
    } catch (error) {
      const message = error instanceof ApiError ? error.message : 'Failed to fetch bot status';
      setBotError(message);
      console.error('Error fetching bot status:', error);
    } finally {
      setBotLoading(false);
    }
  };

  // Check backend health
  const checkBackendHealth = async () => {
    try {
      await healthApi.checkBackend();
      setBackendStatus({ name: 'Backend API', status: 'healthy' });
    } catch (error) {
      setBackendStatus({
        name: 'Backend API',
        status: 'unhealthy',
        message: error instanceof ApiError ? error.message : 'Connection failed',
      });
    }
  };

  // Check alphas health
  const checkAlphasHealth = async () => {
    try {
      await healthApi.checkAlphas();
      setAlphasStatus({ name: 'Bot Alphas', status: 'healthy' });
    } catch (error) {
      setAlphasStatus({
        name: 'Bot Alphas',
        status: 'unhealthy',
        message: error instanceof ApiError ? error.message : 'Connection failed',
      });
    }
  };

  // Handle bot toggle
  const handleToggleBot = async (newState: boolean) => {
    try {
      setBotError(null);
      const updatedStatus = await botApi.toggle(newState);
      setBotStatus(updatedStatus);
    } catch (error) {
      const message = error instanceof ApiError ? error.message : 'Failed to toggle bot';
      setBotError(message);
      throw error; // Re-throw so button can handle it
    }
  };

  // Initial data load
  useEffect(() => {
    fetchBotStatus();
    checkBackendHealth();
    checkAlphasHealth();

    // Poll for updates every 5 seconds
    const interval = setInterval(() => {
      fetchBotStatus();
      checkBackendHealth();
      checkAlphasHealth();
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const getStatusColor = (status: ServiceStatus['status']) => {
    switch (status) {
      case 'healthy':
        return 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200';
      case 'unhealthy':
        return 'bg-red-100 text-red-800 dark:bg-red-900 dark:text-red-200';
      case 'checking':
        return 'bg-gray-100 text-gray-800 dark:bg-gray-600 dark:text-gray-200';
      default:
        return 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200';
    }
  };

  const getStatusText = (status: ServiceStatus['status']) => {
    switch (status) {
      case 'healthy':
        return 'Healthy';
      case 'unhealthy':
        return 'Unhealthy';
      case 'checking':
        return 'Checking...';
      default:
        return 'Unknown';
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-50 to-gray-100 dark:from-gray-900 dark:to-gray-800">
      <div className="container mx-auto px-4 py-16">
        <header className="text-center mb-16">
          <h1 className="text-5xl font-bold text-gray-900 dark:text-white mb-4">
            Trading Bot Dashboard
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-300">
            Multi-service trading platform with real-time monitoring
          </p>
        </header>

        <div className="max-w-4xl mx-auto">
          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-8 mb-8">
            <h2 className="text-2xl font-semibold text-gray-800 dark:text-white mb-4">
              System Status
            </h2>
            <div className="space-y-4">
              <div className="flex items-center justify-between p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                <span className="text-gray-700 dark:text-gray-200 font-medium">Frontend</span>
                <span className="px-3 py-1 bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200 rounded-full text-sm font-semibold">
                  Running
                </span>
              </div>

              <div className="flex items-center justify-between p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                <div className="flex-1">
                  <span className="text-gray-700 dark:text-gray-200 font-medium">
                    {backendStatus.name}
                  </span>
                  {backendStatus.message && (
                    <p className="text-sm text-gray-500 dark:text-gray-400 mt-1">
                      {backendStatus.message}
                    </p>
                  )}
                </div>
                <span className={`px-3 py-1 ${getStatusColor(backendStatus.status)} rounded-full text-sm font-semibold`}>
                  {getStatusText(backendStatus.status)}
                </span>
              </div>

              <div className="flex items-center justify-between p-4 bg-gray-50 dark:bg-gray-700 rounded-lg">
                <div className="flex-1">
                  <span className="text-gray-700 dark:text-gray-200 font-medium">
                    {alphasStatus.name}
                  </span>
                  {alphasStatus.message && (
                    <p className="text-sm text-gray-500 dark:text-gray-400 mt-1">
                      {alphasStatus.message}
                    </p>
                  )}
                </div>
                <span className={`px-3 py-1 ${getStatusColor(alphasStatus.status)} rounded-full text-sm font-semibold`}>
                  {getStatusText(alphasStatus.status)}
                </span>
              </div>
            </div>
          </div>

          <div className="bg-white dark:bg-gray-800 rounded-lg shadow-lg p-8">
            <h2 className="text-2xl font-semibold text-gray-800 dark:text-white mb-4">
              Bot Controls
            </h2>
            <div className="space-y-4">
              <div className="space-y-4">
                <BotStatusCard status={botStatus} loading={botLoading} error={botError} />
                <div className="flex justify-center pt-2">
                  <BotToggleButton
                    isActive={botStatus?.is_active ?? false}
                    onToggle={handleToggleBot}
                    disabled={botLoading || !!botError || backendStatus.status !== 'healthy'}
                  />
                </div>
              </div>
            </div>
          </div>

          <div className="mt-8 text-center text-sm text-gray-500 dark:text-gray-400">
            <p>Service endpoints:</p>
            <div className="mt-2 space-x-4">
              <a
                href="http://localhost:8000/docs"
                target="_blank"
                rel="noopener noreferrer"
                className="text-blue-600 hover:underline"
              >
                Backend API Docs
              </a>
              <span>•</span>
              <a
                href="http://localhost:8080/docs"
                target="_blank"
                rel="noopener noreferrer"
                className="text-blue-600 hover:underline"
              >
                Alphas API Docs
              </a>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
