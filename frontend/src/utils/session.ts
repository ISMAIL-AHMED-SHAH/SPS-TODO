/**
 * Session Management Utility
 * Provides centralized management of user session state
 */

// Define the session state interface
interface SessionState {
  user: { id: number; email: string } | null;
  token: string | null;
  userId: number | null;
  isAuthenticated: boolean;
}

// Global session state
let sessionState: SessionState = {
  user: null,
  token: null,
  userId: null,
  isAuthenticated: false,
};

// List of listeners to notify of session changes
const sessionListeners: Array<(state: SessionState) => void> = [];

/**
 * Initialize session from local storage
 */
export const initializeSession = (): void => {
  const token = localStorage.getItem('auth_token');
  const userIdStr = localStorage.getItem('user_id');

  if (token && userIdStr) {
    const userId = parseInt(userIdStr, 10);

    sessionState = {
      user: { id: userId, email: '' }, // We don't have the email in storage, we'd need to get it from an API
      token,
      userId,
      isAuthenticated: true,
    };
  }

  notifyListeners();
};

/**
 * Update session with new user data
 */
export const updateSession = (userData: { id: number; email: string }, token: string): void => {
  sessionState = {
    user: userData,
    token,
    userId: userData.id,
    isAuthenticated: true,
  };

  // Persist to local storage
  localStorage.setItem('auth_token', token);
  localStorage.setItem('user_id', userData.id.toString());

  notifyListeners();
};

/**
 * Clear the current session
 */
export const clearSession = (): void => {
  sessionState = {
    user: null,
    token: null,
    userId: null,
    isAuthenticated: false,
  };

  // Remove from local storage
  localStorage.removeItem('auth_token');
  localStorage.removeItem('user_id');

  notifyListeners();
};

/**
 * Get the current session state
 */
export const getSession = (): SessionState => {
  return { ...sessionState }; // Return a copy to prevent direct mutations
};

/**
 * Check if user is authenticated
 */
export const isAuthenticated = (): boolean => {
  return sessionState.isAuthenticated;
};

/**
 * Get the current user
 */
export const getCurrentUser = (): { id: number; email: string } | null => {
  return sessionState.user;
};

/**
 * Get the current user ID
 */
export const getCurrentUserId = (): number | null => {
  return sessionState.userId;
};

/**
 * Get the current auth token
 */
export const getAuthToken = (): string | null => {
  return sessionState.token;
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