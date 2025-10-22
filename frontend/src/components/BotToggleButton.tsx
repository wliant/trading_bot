'use client';

import { useState } from 'react';

interface BotToggleButtonProps {
  isActive: boolean;
  onToggle: (newState: boolean) => Promise<void>;
  disabled?: boolean;
}

export default function BotToggleButton({ isActive, onToggle, disabled }: BotToggleButtonProps) {
  const [loading, setLoading] = useState(false);

  const handleClick = async () => {
    if (disabled || loading) return;

    setLoading(true);
    try {
      await onToggle(!isActive);
    } catch (error) {
      console.error('Failed to toggle bot:', error);
      // Error handling is done in parent component
    } finally {
      setLoading(false);
    }
  };

  const buttonText = loading
    ? (isActive ? 'Stopping...' : 'Starting...')
    : (isActive ? 'Stop Bot' : 'Start Bot');

  const buttonColor = isActive
    ? 'bg-red-600 hover:bg-red-700'
    : 'bg-blue-600 hover:bg-blue-700';

  return (
    <button
      onClick={handleClick}
      disabled={disabled || loading}
      className={`px-6 py-2 ${buttonColor} text-white rounded-lg font-medium transition-colors disabled:opacity-50 disabled:cursor-not-allowed`}
    >
      {buttonText}
    </button>
  );
}
