import {
  setSession,
  getSession,
  isAuthenticated,
  clearSession,
  getCurrentUserId as getCurrentSessionUserId
} from '../utils/SessionManager';

// Integrating Better Auth for frontend authentication
import { createAuthClient } from '@better-auth/client';

// Define interfaces for authentication
export interface User {
  id: string; // Better Auth typically uses string IDs
  email: string;
}

export interface SignUpRequest {
  email: string;
  password: string;
}

export interface SignUpResponse {
  user_id: string; // Better Auth typically uses string IDs
  email: string;
  access_token: string;
  token_type: string;
}

export interface SignInRequest {
  email: string;
  password: string;
}

export interface SignInResponse {
  user_id: string; // Better Auth typically uses string IDs
  email: string;
  access_token: string;
  token_type: string;
}

export interface SignOutResponse {
  message: string;
}

/**
 * Better Auth Client Instance
 * Initializes Better Auth client with configuration from environment variables
 */
export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_BETTER_AUTH_URL || 'http://localhost:8000',
  fetchOptions: {
    headers: {
      'Content-Type': 'application/json',
    },
  },
});

/**
 * Authentication Service
 * Provides methods for user authentication (sign up, sign in, sign out) using Better Auth
 */
export class AuthService {
  /**
   * Registers a new user using Better Auth
   */
  static async signUp(userData: SignUpRequest): Promise<SignUpResponse> {
    try {
      const response = await authClient.register({
        email: userData.email,
        password: userData.password,
      });

      if (!response.user) {
        throw new Error('Sign up failed - no user returned');
      }

      // Store the session
      setSession({
        userId: response.user.id,
        email: response.user.email,
        token: response.session?.token || ''
      });

      return {
        user_id: response.user.id,
        email: response.user.email,
        access_token: response.session?.token || '',
        token_type: 'bearer'
      };
    } catch (error) {
      console.error('Better Auth sign up error:', error);
      throw new Error('Sign up failed: ' + (error as Error).message);
    }
  }

  /**
   * Authenticates a user using Better Auth
   */
  static async signIn(credentials: SignInRequest): Promise<SignInResponse> {
    try {
      const response = await authClient.signIn.email({
        email: credentials.email,
        password: credentials.password,
      });

      if (!response.session || !response.user) {
        throw new Error('Sign in failed - invalid credentials');
      }

      // Store the session
      setSession({
        userId: response.user.id,
        email: response.user.email,
        token: response.session.token
      });

      return {
        user_id: response.user.id,
        email: response.user.email,
        access_token: response.session.token,
        token_type: 'bearer'
      };
    } catch (error) {
      console.error('Better Auth sign in error:', error);
      throw new Error('Sign in failed: ' + (error as Error).message);
    }
  }

  /**
   * Signs out the current user using Better Auth
   */
  static async signOut(): Promise<SignOutResponse> {
    try {
      await authClient.signOut();

      // Clear the session
      clearSession();

      return { message: 'Successfully signed out' };
    } catch (error) {
      console.error('Better Auth sign out error:', error);
      throw new Error('Sign out failed: ' + (error as Error).message);
    }
  }

  /**
   * Retrieves the current user's session data
   */
  static getCurrentUser() {
    return getSession();
  }

  /**
   * Checks if the user is authenticated
   */
  static isAuthenticated(): boolean {
    return isAuthenticated();
  }

  /**
   * Gets the current user ID
   */
  static getUserId(): string | null {
    const session = getSession();
    return session ? session.userId : null;
  }

  /**
   * Gets the current user's email
   */
  static getUserEmail(): string | null {
    const session = getSession();
    return session ? session.email : null;
  }

  /**
   * Gets the current authentication token
   */
  static getToken(): string | null {
    const session = getSession();
    return session ? session.token : null;
  }
}