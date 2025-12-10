// Define the Task interface
export interface Task {
  id: number;
  user_id: number;
  title: string;
  description?: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

// Define the Task creation/update interface
export interface TaskInput {
  title: string;
  description?: string;
  completed?: boolean;
}

// Define the TaskCollaborator interface
export interface TaskCollaborator {
  id: number;
  task_id: number;
  user_id: number;
  role: string;
  created_at: string;
  updated_at: string;
  task_title?: string;
  collaborator_email?: string;
}

// Define the interface for sharing tasks
export interface ShareTaskInput {
  task_id: number;
  user_id: number;
  role: string;
}

// Define a generic API error response interface
interface APIErrorResponse {
  detail?: string;
  message?: string;
  error_code?: string;
}

/**
 * Generic function for handling API responses
 * @param response The fetch API response object
 * @returns The parsed JSON response data
 */
async function handleApiResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    let errorDetails = `HTTP Error: ${response.status}`;

    try {
      const errorData: APIErrorResponse = await response.json();
      // Extract error message from different possible fields
      const errorMessage = errorData.detail || errorData.message || `Request failed with status ${response.status}`;
      throw new Error(errorMessage);
    } catch (e) {
      // If we can't parse the response as JSON, throw the original error
      throw new Error(`Network error: ${errorDetails}`);
    }
  }

  // For successful responses that aren't supposed to return data (like DELETE)
  if (response.status === 204) {
    return Promise.resolve(undefined as any);
  }

  return response.json();
}

/**
 * Generic function for making API calls with error handling
 * @param url The API endpoint
 * @param options The fetch options
 * @returns The parsed JSON response data
 */
async function makeApiCall<T>(url: string, options: RequestInit): Promise<T> {
  try {
    const response = await fetch(url, options);
    return await handleApiResponse<T>(response);
  } catch (error) {
    // Log the error for debugging purposes
    console.error('API call failed:', error);
    // Re-throw the error to be handled by the calling function
    throw error;
  }
}

/**
 * Service class for handling API calls related to tasks
 */
export class TasksService {
  private static API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

  /**
   * Retrieve the authentication token from local storage
   * @returns The auth token or null if not found
   */
  private static getAuthToken(): string | null {
    const token = localStorage.getItem('auth_token');
    if (!token) {
      throw new Error('Authentication token not found. Please log in again.');
    }
    return token;
  }

  /**
   * Get all tasks for a user
   */
  static async getUserTasks(userId: number): Promise<Task[]> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
    };

    const url = `${this.API_BASE}/api/${userId}/tasks`;
    return makeApiCall<Task[]>(url, options);
  }

  /**
   * Get a specific task by ID
   */
  static async getTask(userId: number, taskId: number): Promise<Task> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
    };

    const url = `${this.API_BASE}/api/${userId}/tasks/${taskId}`;
    return makeApiCall<Task>(url, options);
  }

  /**
   * Create a new task
   */
  static async createTask(userId: number, taskData: TaskInput): Promise<Task> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(taskData),
    };

    const url = `${this.API_BASE}/api/${userId}/tasks`;
    return makeApiCall<Task>(url, options);
  }

  /**
   * Update an existing task
   */
  static async updateTask(userId: number, taskId: number, taskData: TaskInput): Promise<Task> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'PUT',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(taskData),
    };

    const url = `${this.API_BASE}/api/${userId}/tasks/${taskId}`;
    return makeApiCall<Task>(url, options);
  }

  /**
   * Delete a task
   */
  static async deleteTask(userId: number, taskId: number): Promise<void> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    };

    const url = `${this.API_BASE}/api/${userId}/tasks/${taskId}`;
    return makeApiCall<void>(url, options);
  }

  /**
   * Update task completion status
   */
  static async updateTaskCompletion(userId: number, taskId: number, completed: boolean): Promise<Task> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'PATCH',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ completed }),
    };

    const url = `${this.API_BASE}/api/${userId}/tasks/${taskId}/complete`;
    return makeApiCall<Task>(url, options);
  }

  /**
   * Share a task with another user
   */
  static async shareTask(userId: number, taskId: number, shareData: ShareTaskInput): Promise<TaskCollaborator> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(shareData),
    };

    const url = `${this.API_BASE}/api/${userId}/tasks/${taskId}/share`;
    return makeApiCall<TaskCollaborator>(url, options);
  }

  /**
   * Remove a collaborator from a task
   */
  static async removeTaskShare(userId: number, taskId: number, collaboratorUserId: number): Promise<void> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    };

    const url = `${this.API_BASE}/api/${userId}/tasks/${taskId}/share/${collaboratorUserId}`;
    return makeApiCall<void>(url, options);
  }

  /**
   * Update collaborator role on a task
   */
  static async updateTaskCollaboratorRole(
    userId: number,
    taskId: number,
    collaboratorUserId: number,
    role: string
  ): Promise<TaskCollaborator> {
    const token = this.getAuthToken();

    const options: RequestInit = {
      method: 'PUT',
      headers: {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ role }),
    };

    const url = `${this.API_BASE}/api/${userId}/tasks/${taskId}/share/${collaboratorUserId}`;
    return makeApiCall<TaskCollaborator>(url, options);
  }
}