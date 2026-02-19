"""
Multi-Agent News Pipeline - Main Entry Point

This is the main entry point for the Multi-Agent News Pipeline system.
Run this script to process news topics through the three-agent pipeline:
1. Research Agent - Gathers and verifies information
2. Summarizer Agent - Filters and prioritizes content
3. Reporter Agent - Creates final news article

Usage:
    python main.py
    
    or with a specific topic:
    
    python main.py --topic "Your news topic here"
"""

import sys
import argparse
from config import Config
from orchestrator import NewsOrchestrator
from monitoring import PipelineMonitor


def print_banner():
    """Print welcome banner"""
    banner = """
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║        MULTI-AGENT NEWS PIPELINE                              ║
║        Task Decomposition with Specialized Agents             ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝

System Components:
  🔍 Research Agent    - Gathers and verifies information
  📊 Summarizer Agent  - Filters and prioritizes content  
  ✍️  Reporter Agent    - Creates final news article
  
  🧠 Memory System     - Shared context across agents
  📈 Monitoring        - Logging and performance tracking
  🎯 Orchestrator      - Agent coordination and workflow
"""
    print(banner)


def get_user_topic() -> str:
    """Get news topic from user input"""
    print("\n📰 Enter a news topic to research and write about:")
    print("   Example: 'Recent advances in AI technology'")
    print("   Example: 'Climate change impact on agriculture'\n")
    
    topic = input("Topic: ").strip()
    
    if not topic:
        print("❌ Error: Topic cannot be empty")
        sys.exit(1)
    
    return topic


def display_article(article: str):
    """Display the final article with formatting"""
    print("\n" + "="*80)
    print("📄 FINAL ARTICLE")
    print("="*80 + "\n")
    print(article)
    print("\n" + "="*80)


def main():
    """Main execution function"""
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description="Multi-Agent News Pipeline - Generate news articles using specialized AI agents"
    )
    parser.add_argument(
        '--topic', 
        type=str, 
        help='News topic to research and write about'
    )
    parser.add_argument(
        '--no-save',
        action='store_true',
        help='Do not save the article to file'
    )
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug logging'
    )
    
    args = parser.parse_args()
    
    try:
        # Print banner
        print_banner()
        
        # Validate configuration
        print("🔧 Validating configuration...")
        Config.validate()
        print("✅ Configuration validated successfully\n")
        
        # Get topic from args or user input
        if args.topic:
            topic = args.topic
            print(f"📰 Topic: {topic}\n")
        else:
            topic = get_user_topic()
        
        # Set log level if debug mode
        log_level = "DEBUG" if args.debug else Config.LOG_LEVEL
        
        # Initialize orchestrator
        monitor = PipelineMonitor(log_level=log_level)
        orchestrator = NewsOrchestrator(monitor=monitor)
        
        # Run the pipeline
        result = orchestrator.run_pipeline(
            topic=topic,
            save_to_file=not args.no_save
        )
        
        # Display results
        if result["success"]:
            display_article(result["final_article"])
            
            # Show where article was saved
            if not args.no_save:
                print(f"\n💾 Article saved to the 'output_articles' directory")
            
            print("\n✅ Pipeline completed successfully!")
            return 0
        else:
            print(f"\n❌ Pipeline failed: {result.get('error', 'Unknown error')}")
            return 1
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Pipeline interrupted by user")
        return 130
    
    except ValueError as e:
        print(f"\n❌ Configuration Error: {str(e)}")
        print("\n💡 Please check your .env file and ensure all required variables are set:")
        print("   - AZURE_OPENAI_API_KEY")
        print("   - AZURE_OPENAI_ENDPOINT")
        print("   - AZURE_DEPLOYMENT_NAME")
        return 1
    
    except Exception as e:
        print(f"\n❌ Unexpected Error: {str(e)}")
        if args.debug:
            import traceback
            traceback.print_exc()
        return 1


def run_example():
    """Run an example pipeline (can be imported and used programmatically)"""
    Config.validate()
    orchestrator = NewsOrchestrator()
    
    example_topic = "The impact of artificial intelligence on modern journalism"
    print(f"Running example with topic: {example_topic}")
    
    result = orchestrator.run_pipeline(example_topic)
    
    if result["success"]:
        print("\nFinal Article:")
        print(result["final_article"])
    
    return result


if __name__ == "__main__":
    sys.exit(main())
