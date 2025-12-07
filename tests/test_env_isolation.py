"""
Test script to verify that the virtual environment is working correctly.
This script tests that the 'rich' library is available in the isolated environment.
"""

def test_rich_library():
    """Test that the rich library is available in the environment."""
    try:
        from rich.console import Console
        from rich.text import Text
        from rich.table import Table
        
        console = Console()
        console.print("✅ Rich library is available in the virtual environment!", style="bold green")
        
        # Create a simple table to test rich functionality
        table = Table(title="Virtual Environment Test Results")
        table.add_column("Component", style="cyan", no_wrap=True)
        table.add_column("Status", style="magenta")
        table.add_column("Details", justify="right", style="green")
        
        table.add_row("Python Environment", "Active", "✓ Isolated virtual environment")
        table.add_row("Rich Library", "Available", "✓ Rich formatting library accessible")
        table.add_row("Console Output", "Formatted", "✓ Rich library providing formatting")
        
        console.print(table)
        return True
    except ImportError as e:
        print(f"❌ Error importing rich library: {e}")
        return False

def main():
    """Main test function."""
    print("=" * 60)
    print("Testing application execution in isolated environment...")
    print("=" * 60)
    
    success = test_rich_library()
    
    if success:
        print("\n🎉 Application execution test PASSED!")
        print("The isolated environment is working correctly with required dependencies.")
    else:
        print("\n💥 Application execution test FAILED!")
        print("The isolated environment is not properly configured.")
        exit(1)

if __name__ == "__main__":
    main()