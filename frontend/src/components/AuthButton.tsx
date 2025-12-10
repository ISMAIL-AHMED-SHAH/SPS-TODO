'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { useRouter } from 'next/navigation';
import { AuthService } from '../services/auth';

export const AuthButton = () => {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [userId, setUserId] = useState<number | null>(null);
  const router = useRouter();

  // Check authentication status on component mount
  useEffect(() => {
    const checkAuthStatus = () => {
      const token = AuthService.getToken();
      const currentUserId = AuthService.getUserId();
      setIsAuthenticated(!!token);
      setUserId(currentUserId);
    };

    checkAuthStatus();

    // Add event listener for auth changes (if needed)
    window.addEventListener('storage', checkAuthStatus);

    return () => {
      window.removeEventListener('storage', checkAuthStatus);
    };
  }, []);

  const handleSignOut = async () => {
    try {
      await AuthService.signOut();
      setIsAuthenticated(false);
      setUserId(null);
      router.push('/');
      router.refresh(); // Refresh the router to update the UI
    } catch (error) {
      console.error('Sign out error:', error);
    }
  };

  if (isAuthenticated && userId) {
    return (
      <div className="flex items-center space-x-4">
        <span className="text-sm text-gray-700">
          User ID: {userId}
        </span>
        <button
          onClick={handleSignOut}
          className="ml-4 px-4 py-2 text-sm font-medium text-white bg-red-600 rounded-md hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500"
        >
          Sign out
        </button>
      </div>
    );
  }

  return (
    <div className="flex items-center space-x-4">
      <Link
        href="/signin"
        className="px-4 py-2 text-sm font-medium text-white bg-indigo-600 rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
      >
        Sign in
      </Link>
      <Link
        href="/signup"
        className="px-4 py-2 text-sm font-medium text-gray-700 bg-gray-100 rounded-md hover:bg-gray-200 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-500"
      >
        Sign up
      </Link>
    </div>
  );
};