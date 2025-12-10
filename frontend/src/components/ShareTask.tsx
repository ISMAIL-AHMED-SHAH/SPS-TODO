/**
 * ShareTask component for frontend/src/components/ShareTask.tsx
 * Component to handle sharing tasks with other users
 */
import React, { useState, useEffect } from 'react';
import { Task } from '@/src/types/task';

interface ShareTaskProps {
  task: Task;
}

interface TaskCollaborator {
  id: number;
  task_id: number;
  user_id: number;
  role: string;
  created_at: string;
  updated_at: string;
  task_title?: string;
  collaborator_email?: string;
}

const ShareTask: React.FC<ShareTaskProps> = ({ task }) => {
  const [userId, setUserId] = useState('');
  const [role, setRole] = useState('viewer');
  const [collaborators, setCollaborators] = useState<TaskCollaborator[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);

  // Function to fetch existing collaborators for this task
  const fetchCollaborators = async () => {
    try {
      setLoading(true);
      setError(null);

      const token = localStorage.getItem('auth_token');
      if (!token) {
        throw new Error('Authentication token not found');
      }

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/${task.user_id}/tasks/${task.id}`, {
        method: 'GET',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || `Failed to fetch collaborators: ${response.status}`);
      }

      // Note: The API may need to be updated to return collaborators with tasks
      // For now, this is a placeholder implementation
      const data = await response.json();
      // Extract collaborators from the response
      setCollaborators(data.collaborators || []);
    } catch (err) {
      setError('Failed to load collaborators: ' + (err as Error).message);
    } finally {
      setLoading(false);
    }
  };

  // Fetch existing collaborators for this task
  useEffect(() => {
    fetchCollaborators();
  }, [task.id]);

  const handleShare = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSuccess(null);

    if (!userId) {
      setError('User ID is required');
      return;
    }

    const parsedUserId = parseInt(userId, 10);
    if (isNaN(parsedUserId)) {
      setError('User ID must be a valid number');
      return;
    }

    try {
      setLoading(true);

      const token = localStorage.getItem('auth_token');
      if (!token) {
        throw new Error('Authentication token not found');
      }

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/${task.user_id}/tasks/${task.id}/share`, {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          user_id: parsedUserId,
          role: role,
        }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || `Failed to share task: ${response.status}`);
      }

      setSuccess('Task shared successfully!');
      setUserId('');
      fetchCollaborators(); // Refresh the collaborators list
    } catch (err) {
      setError('Failed to share task: ' + (err as Error).message);
    } finally {
      setLoading(false);
    }
  };

  const handleRemoveCollaborator = async (collaboratorUserId: number) => {
    try {
      setLoading(true);
      setError(null);

      const token = localStorage.getItem('auth_token');
      if (!token) {
        throw new Error('Authentication token not found');
      }

      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/${task.user_id}/tasks/${task.id}/share/${collaboratorUserId}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || `Failed to remove collaborator: ${response.status}`);
      }

      setSuccess('Collaborator removed successfully!');
      fetchCollaborators(); // Refresh the collaborators list
    } catch (err) {
      setError('Failed to remove collaborator: ' + (err as Error).message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="border-t pt-6 mt-6" role="region" aria-labelledby="share-task-heading">
      <h3 id="share-task-heading" className="text-lg font-medium text-gray-900 mb-4">Share this Task</h3>

      <form onSubmit={handleShare} className="space-y-4">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label htmlFor="user-id-input" className="block text-sm font-medium text-gray-700 mb-1">
              User ID:
            </label>
            <input
              type="number"
              id="user-id-input"
              value={userId}
              onChange={(e) => setUserId(e.target.value)}
              placeholder="Enter user ID to share with"
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm"
              aria-describedby="user-id-description"
            />
            <p id="user-id-description" className="mt-1 text-xs text-gray-500">
              Enter the numeric ID of the user you want to share this task with
            </p>
          </div>

          <div>
            <label htmlFor="role-select" className="block text-sm font-medium text-gray-700 mb-1">
              Role:
            </label>
            <select
              id="role-select"
              value={role}
              onChange={(e) => setRole(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm"
              aria-describedby="role-description"
            >
              <option value="viewer">Viewer</option>
              <option value="editor">Editor</option>
              <option value="admin">Admin</option>
            </select>
            <p id="role-description" className="mt-1 text-xs text-gray-500">
              Choose the level of access for the collaborator
            </p>
          </div>
        </div>

        <div className="flex items-center">
          <button
            type="submit"
            disabled={loading}
            className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 disabled:opacity-50"
            aria-label="Share task with user"
          >
            {loading ? (
              <span className="flex items-center">
                <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                Sharing...
              </span>
            ) : (
              'Share Task'
            )}
          </button>
        </div>
      </form>

      {error && (
        <div
          className="mt-4 rounded-md bg-red-50 p-4"
          role="alert"
          aria-live="assertive"
        >
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-red-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <h3 className="text-sm font-medium text-red-800">{error}</h3>
            </div>
          </div>
        </div>
      )}

      {success && (
        <div
          className="mt-4 rounded-md bg-green-50 p-4"
          role="status"
          aria-live="polite"
        >
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-green-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <h3 className="text-sm font-medium text-green-800">{success}</h3>
            </div>
          </div>
        </div>
      )}

      {collaborators.length > 0 && (
        <div className="mt-6" aria-label="Task collaborators list">
          <h4 className="text-md font-medium text-gray-700 mb-2">Shared with:</h4>
          <ul className="border rounded-md divide-y">
            {collaborators.map((collaborator) => (
              <li
                key={`${collaborator.id}-${collaborator.user_id}`}
                className="p-3 flex justify-between items-center"
                role="listitem"
              >
                <div>
                  <p className="text-sm font-medium text-gray-900">
                    User ID: {collaborator.user_id}
                    {collaborator.collaborator_email && ` (${collaborator.collaborator_email})`}
                  </p>
                  <p className="text-sm text-gray-500">Role: {collaborator.role}</p>
                </div>
                <button
                  onClick={() => handleRemoveCollaborator(collaborator.user_id)}
                  disabled={loading}
                  className="ml-4 inline-flex items-center px-3 py-1 border border-transparent text-sm leading-4 font-medium rounded-md text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:opacity-50"
                  aria-label={`Remove user ${collaborator.user_id} from task sharing`}
                >
                  Remove
                </button>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default ShareTask;