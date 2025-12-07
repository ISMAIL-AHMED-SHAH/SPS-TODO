#!/usr/bin/env python3
"""
Main application entry point for the Todo Console Application.

This module initializes and runs the main application loop.
It serves as the primary interface for users to interact with the todo list functionality.
"""

from src.cli.cli_interface import CLIInterface


def main():
    """
    Entry point for the Todo Console Application.
    Initializes the CLI interface and starts the main application loop.
    """
    print("Initializing Todo Console Application...")
    
    # Create an instance of the CLI interface
    cli = CLIInterface()
    
    print("Application initialized successfully!")
    print("Starting application loop...\n")
    
    # Start the main application loop
    cli.run_application_loop()


if __name__ == "__main__":
    main()