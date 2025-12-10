/**
 * Session Manager
 * Provides centralized management of user session state with Better Auth integration
 */

// Interface for session data
export interface SessionData {
  userId: string;  // Better Auth typically uses string IDs
  email: string;
  token: string;
}

// Define the session state interface
interface SessionState {
  session: SessionData | null;
  isAuthenticated: boolean;
}

// Global session state
let sessionState: SessionState = {
  session: null,
  isAuthenticated: false,
};

// List of listeners to notify of session changes
const sessionListeners: Array<(state: SessionState) => void> = [];

/**
 * Initialize session from local storage or cookies
 */
export const initializeSession = (): void => {
  // For Better Auth, we'll check for session data in localStorage
  const sessionDataStr = localStorage.getItem('better-auth-session');

  if (sessionDataStr) {
    try {
      const sessionData: SessionData = JSON.parse(sessionDataStr);
      sessionState = {
        session: sessionData,
        isAuthenticated: true,
      };
    } catch (error) {
      console.error('Failed to parse session data:', error);
      // Clear corrupted session data
      localStorage.removeItem('better-auth-session');
    }
  }

  notifyListeners();
};

/**
 * Set session with user data
 */
export const setSession = (sessionData: SessionData): void => {
  sessionState = {
    session: sessionData,
    isAuthenticated: true,
  };

  // Store in local storage
  localStorage.setItem('better-auth-session', JSON.stringify(sessionData));

  notifyListeners();
};

/**
 * Get the current session data
 */
export const getSession = (): SessionData | null => {
  return sessionState.session;
};

/**
 * Check if user is authenticated
 */
export const isAuthenticated = (): boolean => {
  return sessionState.isAuthenticated;
};

/**
 * Get the current user ID
 */
export const getCurrentUserId = (): string | null => {
  return sessionState.session?.userId || null;
};

/**
 * Get the current user email
 */
export const getCurrentUserEmail = (): string | null => {
  return sessionState.session?.email || null;
};

/**
 * Get the current auth token
 */
export const getCurrentToken = (): string | null => {
  return sessionState.session?.token || null;
};

/**
 * Clear the current session
 */
export const clearSession = (): void => {
  sessionState = {
    session: null,
    isAuthenticated: false,
  };

  // Remove from local storage
  localStorage.removeItem('better-auth-session');

  notifyListeners();
};

/**
 * Add a listener to be notified of session changes
 */
export const addSessionListener = (listener: (state: SessionState) => void): void => {
  sessionListeners.push(listener);
};

/**
 * Remove a session listener
 */
export const removeSessionListener = (listener: (state: SessionState) => void): void => {
  const index = sessionListeners.indexOf(listener);
  if (index > -1) {
    sessionListeners.splice(index, 1);
  }
};

/**
 * Notify all listeners of a session state change
 */
const notifyListeners = (): void => {
  sessionListeners.forEach(listener => listener(getSession()));
};

// Initialize session when this module is loaded
initializeSession();