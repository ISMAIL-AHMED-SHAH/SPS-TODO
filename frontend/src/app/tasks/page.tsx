'use client';

import { useState, useEffect } from 'react';
import { TaskList } from '@/src/components/TaskList';
import { TaskForm } from '@/src/components/TaskForm';
import { TasksService, Task } from '@/src/services/tasks';
import { AuthService } from '@/src/services/auth';

export default function TasksPage() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // Load tasks from API
  useEffect(() => {
    const fetchTasks = async () => {
      try {
        // Check if user is authenticated using AuthService
        if (!AuthService.isAuthenticated()) {
          setError('Authentication required');
          return;
        }

        // Get user ID from AuthService
        const userId = AuthService.getUserId();
        if (!userId) {
          setError('Invalid user session');
          return;
        }

        const tasksData = await TasksService.getUserTasks(userId);
        setTasks(tasksData);
      } catch (err) {
        console.error('Failed to fetch tasks:', err);
        setError(err instanceof Error ? err.message : 'Failed to load tasks');
      } finally {
        setLoading(false);
      }
    };

    fetchTasks();
  }, []);

  // Function to add a new task
  const addTask = async (title: string, description?: string) => {
    try {
      // Check if user is authenticated using AuthService
      if (!AuthService.isAuthenticated()) {
        setError('Authentication required');
        return;
      }

      // Get user ID from AuthService
      const userId = AuthService.getUserId();
      if (!userId) {
        setError('Invalid user session');
        return;
      }

      const newTask = await TasksService.createTask(userId, { title, description });
      setTasks([...tasks, newTask]);
    } catch (err) {
      console.error('Failed to add task:', err);
      setError(err instanceof Error ? err.message : 'Failed to add task');
    }
  };

  // Function to toggle task completion
  const toggleTaskCompletion = async (taskId: number, completed: boolean) => {
    try {
      // Check if user is authenticated using AuthService
      if (!AuthService.isAuthenticated()) {
        setError('Authentication required');
        return;
      }

      // Get user ID from AuthService
      const userId = AuthService.getUserId();
      if (!userId) {
        setError('Invalid user session');
        return;
      }

      const updatedTask = await TasksService.updateTaskCompletion(userId, taskId, completed);
      setTasks(tasks.map(task =>
        task.id === taskId ? { ...task, completed: updatedTask.completed } : task
      ));
    } catch (err) {
      console.error('Failed to update task:', err);
      setError(err instanceof Error ? err.message : 'Failed to update task');
    }
  };

  // Function to delete a task
  const deleteTask = async (taskId: number) => {
    try {
      // Check if user is authenticated using AuthService
      if (!AuthService.isAuthenticated()) {
        setError('Authentication required');
        return;
      }

      // Get user ID from AuthService
      const userId = AuthService.getUserId();
      if (!userId) {
        setError('Invalid user session');
        return;
      }

      await TasksService.deleteTask(userId, taskId);
      setTasks(tasks.filter(task => task.id !== taskId));
    } catch (err) {
      console.error('Failed to delete task:', err);
      setError(err instanceof Error ? err.message : 'Failed to delete task');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-2xl font-bold">Loading tasks...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-2xl font-bold text-red-500">Error: {error}</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-12">
          <h1 className="text-3xl font-extrabold text-gray-900 sm:text-4xl">
            Your Tasks
          </h1>
          <p className="mt-3 text-xl text-gray-500">
            Manage your tasks efficiently
          </p>
        </div>

        <div className="bg-white shadow rounded-lg p-6 mb-8">
          <TaskForm onAddTask={addTask} />
        </div>

        <div className="bg-white shadow rounded-lg overflow-hidden">
          <TaskList
            tasks={tasks}
            onToggleCompletion={toggleTaskCompletion}
            onDeleteTask={deleteTask}
          />
        </div>
      </div>
    </div>
  );
}