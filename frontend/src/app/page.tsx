'use client';

import Link from 'next/link';
import { useEffect, useState } from 'react';
import { Announcer, AriaUtils } from '@/src/utils/accessibility';

export default function Home() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [skipLinkTarget] = useState('#main-content');

  // Check authentication status
  useEffect(() => {
    // Check if user is authenticated by looking for JWT token in localStorage
    const token = localStorage.getItem('auth_token');
    setIsAuthenticated(!!token);
  }, []);

  // Announce page changes for screen readers
  useEffect(() => {
    if (isAuthenticated) {
      Announcer.getInstance().announce('You are now signed in. You can view your tasks.', 'polite');
    } else {
      Announcer.getInstance().announce('You are on the home page. Sign in or create an account to manage your tasks.', 'polite');
    }
  }, [isAuthenticated]);

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      {/* Skip navigation link for screen readers */}
      <a
        id="skip-nav"
        href="#main-content"
        className="sr-only sr-only-focusable focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-50 focus:px-4 focus:py-2 focus:bg-white focus:text-black focus:border focus:rounded"
      >
        Skip to main content
      </a>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center" role="banner">
          <h1
            className="text-4xl font-extrabold text-gray-900 sm:text-5xl sm:tracking-tight lg:text-6xl"
            tabIndex={-1}
            id="main-content"
          >
            Todo Web Application
          </h1>
          <p
            className="mt-6 max-w-lg mx-auto text-xl text-gray-500"
            aria-label="Application description"
          >
            Manage your tasks efficiently with our secure, multi-user platform.
          </p>

          <div className="mt-10 flex justify-center gap-4">
            {isAuthenticated ? (
              <Link
                href="/tasks"
                className="inline-flex items-center px-6 py-3 border border-transparent text-base font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
                aria-label="View your tasks"
              >
                View Tasks
              </Link>
            ) : (
              <>
                <Link
                  href="/signin"
                  className="inline-flex items-center px-6 py-3 border border-transparent text-base font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
                  aria-label="Sign in to your account"
                >
                  Sign In
                </Link>
                <Link
                  href="/signup"
                  className="inline-flex items-center px-6 py-3 border border-transparent text-base font-medium rounded-md shadow-sm text-indigo-700 bg-indigo-100 hover:bg-indigo-200 focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
                  aria-label="Create a new account"
                >
                  Sign Up
                </Link>
              </>
            )}
          </div>
        </div>

        <section
          className="mt-16"
          aria-labelledby="features-heading"
          tabIndex={-1}
        >
          <h2 id="features-heading" className="sr-only">Application Features</h2>

          <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-3">
            <div
              className="bg-white p-6 rounded-lg shadow"
              role="region"
              aria-labelledby="feature-1"
            >
              <h3
                id="feature-1"
                className="text-lg font-medium text-gray-900"
                tabIndex={-1}
              >
                Task Management
              </h3>
              <p
                className="mt-2 text-gray-500"
                tabIndex={-1}
              >
                Create, update, and manage your personal tasks with ease.
              </p>
            </div>

            <div
              className="bg-white p-6 rounded-lg shadow"
              role="region"
              aria-labelledby="feature-2"
            >
              <h3
                id="feature-2"
                className="text-lg font-medium text-gray-900"
                tabIndex={-1}
              >
                Secure Authentication
              </h3>
              <p
                className="mt-2 text-gray-500"
                tabIndex={-1}
              >
                Your data is protected with industry-standard security measures.
              </p>
            </div>

            <div
              className="bg-white p-6 rounded-lg shadow"
              role="region"
              aria-labelledby="feature-3"
            >
              <h3
                id="feature-3"
                className="text-lg font-medium text-gray-900"
                tabIndex={-1}
              >
                User Privacy
              </h3>
              <p
                className="mt-2 text-gray-500"
                tabIndex={-1}
              >
                Tasks are private to your account and never shared without permission.
              </p>
            </div>
          </div>
        </section>
      </div>
    </div>
  );
}