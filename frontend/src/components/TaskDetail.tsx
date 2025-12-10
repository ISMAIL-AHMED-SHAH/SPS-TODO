'use client';

import { useState } from 'react';
import { Task } from '@/src/app/tasks/page';
import { ShareTask } from '@/src/components/ShareTask';

interface TaskDetailProps {
  task: Task;
  onToggleCompletion: (id: number, completed: boolean) => void;
  onDeleteTask: (id: number) => void;
  onBack: () => void;
}

export const TaskDetail = ({ task, onToggleCompletion, onDeleteTask, onBack }: TaskDetailProps) => {
  const [isEditing, setIsEditing] = useState(false);
  const [title, setTitle] = useState(task.title);
  const [description, setDescription] = useState(task.description || '');

  const handleSave = () => {
    // In a real implementation, you would make an API call to update the task
    alert(`Task updated: ${title}`);
    setIsEditing(false);
  };

  return (
    <div className="bg-white shadow rounded-lg p-4 sm:p-6">
      {/* Header section - stack buttons vertically on mobile */}
      <div className="flex flex-col sm:flex-row sm:justify-between sm:items-start gap-4">
        <button
          onClick={onBack}
          className="text-indigo-600 hover:text-indigo-900 mb-2 sm:mb-0"
        >
          ← Back to Tasks
        </button>

        {/* Action buttons - wrap on small screens */}
        <div className="flex flex-wrap gap-2">
          <button
            onClick={() => onToggleCompletion(task.id, !task.completed)}
            className={`px-3 py-1 rounded-md text-sm font-medium ${
              task.completed
                ? 'bg-green-100 text-green-800 hover:bg-green-200'
                : 'bg-yellow-100 text-yellow-800 hover:bg-yellow-200'
            }`}
          >
            {task.completed ? 'Completed' : 'Mark Complete'}
          </button>
          <button
            onClick={() => setIsEditing(!isEditing)}
            className="px-3 py-1 border border-gray-300 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-50"
          >
            {isEditing ? 'Cancel' : 'Edit'}
          </button>
          <button
            onClick={() => onDeleteTask(task.id)}
            className="px-3 py-1 border border-transparent rounded-md text-sm font-medium text-white bg-red-600 hover:bg-red-700"
          >
            Delete
          </button>
        </div>
      </div>

      {isEditing ? (
        <div className="mt-6 space-y-4">
          <div>
            <label htmlFor="task-title" className="block text-sm font-medium text-gray-700">
              Title
            </label>
            <input
              type="text"
              id="task-title"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm"
            />
          </div>
          <div>
            <label htmlFor="task-description" className="block text-sm font-medium text-gray-700">
              Description
            </label>
            <textarea
              id="task-description"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              rows={4}
              className="mt-1 block w-full border border-gray-300 rounded-md shadow-sm py-2 px-3 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm"
            />
          </div>
          <div className="flex justify-end">
            <button
              onClick={handleSave}
              className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            >
              Save Changes
            </button>
          </div>
        </div>
      ) : (
        <div className="mt-6">
          <h2 className={`text-xl sm:text-2xl font-bold ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
            {task.title}
          </h2>
          {task.description && (
            <div className="mt-4 text-gray-700">
              <p>{task.description}</p>
            </div>
          )}

          {/* Responsive grid for task metadata */}
          <div className="mt-6 grid grid-cols-1 sm:grid-cols-2 gap-4 text-sm text-gray-500">
            <div>
              <p className="font-medium">Created</p>
              <p>{new Date(task.created_at).toLocaleString()}</p>
            </div>
            <div>
              <p className="font-medium">Updated</p>
              <p>{new Date(task.updated_at).toLocaleString()}</p>
            </div>
          </div>

          {/* Sharing functionality section */}
          <div className="mt-8 border-t pt-6">
            <h3 className="text-lg font-medium text-gray-900 mb-4">Share this Task</h3>
            <ShareTask task={task} />
          </div>
        </div>
      )}
    </div>
  );
};