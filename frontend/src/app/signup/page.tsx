'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { AuthService } from '@/src/services/auth';
import { Announcer } from '@/src/utils/accessibility';

export default function SignUpPage() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [error, setError] = useState('');
  const [successMessage, setSuccessMessage] = useState('');
  const router = useRouter();

  // Announce form errors and successes for screen readers
  useEffect(() => {
    if (error) {
      Announcer.getInstance().announce(error, 'assertive');
    }
    if (successMessage) {
      Announcer.getInstance().announce(successMessage, 'polite');
    }
  }, [error, successMessage]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    // Clear previous errors
    setError('');
    setSuccessMessage('');

    // Basic validation
    if (password !== confirmPassword) {
      setError('Passwords do not match');
      return;
    }

    if (password.length < 8) {
      setError('Password must be at least 8 characters long');
      return;
    }

    try {
      // Call the auth service to sign up
      const response = await AuthService.signUp({
        email,
        password
      });

      // Store the authentication token
      AuthService.storeToken(response.access_token, response.user_id);

      // Set success message
      setSuccessMessage('Account created successfully. Redirecting to tasks...');

      // Redirect to the tasks page after a short delay
      setTimeout(() => {
        router.push('/tasks');
        router.refresh(); // Refresh the router to update the authentication status
      }, 1500);
    } catch (err) {
      console.error('Sign up error:', err);
      setError(err instanceof Error ? err.message : 'An error occurred during sign up');
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      {/* Screen reader announcement area */}
      <div aria-live="polite" aria-atomic="true" className="sr-only" id="feedback"></div>

      {/* Skip navigation link for screen readers */}
      <a
        href="#main-content"
        className="sr-only sr-only-focusable focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-50 focus:px-4 focus:py-2 focus:bg-white focus:text-black focus:border focus:rounded"
      >
        Skip to main content
      </a>

      <div className="max-w-md w-full space-y-8" id="main-content">
        <div>
          <h1 className="mt-6 text-center text-3xl font-extrabold text-gray-900">
            Create your account
          </h1>
          <p className="mt-2 text-center text-sm text-gray-600">
            Join our task management platform today
          </p>
        </div>

        <form className="mt-8 space-y-6" onSubmit={handleSubmit} aria-label="Sign up form">
          {(error || successMessage) && (
            <div
              className={`rounded-md p-4 ${error ? 'bg-red-50' : 'bg-green-50'}`}
              role={error ? 'alert' : 'status'}
              aria-live={error ? 'assertive' : 'polite'}
            >
              <div className={`text-sm ${error ? 'text-red-700' : 'text-green-700'}`}>
                {error || successMessage}
              </div>
            </div>
          )}

          <div className="rounded-md shadow-sm -space-y-px">
            <div>
              <label htmlFor="email-address" className="block text-sm font-medium text-gray-700 mb-1">
                Email address <span className="text-red-500" aria-label="required">*</span>
              </label>
              <input
                id="email-address"
                name="email"
                type="email"
                autoComplete="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-t-md focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 focus:z-10 sm:text-sm"
                placeholder="Email address"
                aria-describedby="email-help"
              />
              <p id="email-help" className="mt-1 text-xs text-gray-500">
                We'll use this email to log in and communicate with you.
              </p>
            </div>
            <div className="mt-4">
              <label htmlFor="password" className="block text-sm font-medium text-gray-700 mb-1">
                Password <span className="text-red-500" aria-label="required">*</span>
              </label>
              <input
                id="password"
                name="password"
                type="password"
                aria-label="Password"
                autoComplete="new-password"
                required
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                className="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 focus:z-10 sm:text-sm"
                placeholder="Password"
                aria-describedby="password-help"
              />
              <p id="password-help" className="mt-1 text-xs text-gray-500">
                Password must be at least 8 characters long.
              </p>
            </div>
            <div className="mt-4">
              <label htmlFor="confirm-password" className="block text-sm font-medium text-gray-700 mb-1">
                Confirm Password <span className="text-red-500" aria-label="required">*</span>
              </label>
              <input
                id="confirm-password"
                name="confirm-password"
                type="password"
                aria-label="Confirm Password"
                autoComplete="new-password"
                required
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                className="appearance-none rounded-none relative block w-full px-3 py-2 border border-gray-300 placeholder-gray-500 text-gray-900 rounded-b-md focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 focus:z-10 sm:text-sm"
                placeholder="Confirm Password"
              />
            </div>
          </div>

          <div>
            <button
              type="submit"
              className="group relative w-full flex justify-center py-2 px-4 border border-transparent text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
              aria-label="Sign up"
            >
              <span className="absolute left-0 inset-y-0 flex items-center pl-3">
                {/* Lock icon for accessibility */}
                <svg className="h-5 w-5 text-indigo-500 group-hover:text-indigo-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">
                  <path fillRule="evenodd" d="M5 9V7a5 5 0 0110 0v2a2 2 0 012 2v5a2 2 0 01-2 2H5a2 2 0 01-2-2v-5a2 2 0 012-2zm8-2v2H7V7a3 3 0 016 0z" clipRule="evenodd" />
                </svg>
              </span>
              Create Account
            </button>
          </div>
        </form>

        <div className="text-center mt-4">
          <p className="text-sm text-gray-600">
            Already have an account?{' '}
            <Link
              href="/signin"
              className="font-medium text-indigo-600 hover:text-indigo-500"
              aria-label="Sign in to your existing account"
            >
              Sign in
            </Link>
          </p>
        </div>
      </div>
    </div>
  );
}