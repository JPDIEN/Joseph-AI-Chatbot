#!/usr/bin/env python3
"""
Simple terminal version of Lab 3 - PDF Reading Demo
This demonstrates the PDF reading functionality without requiring API keys.
"""

from pypdf import PdfReader

def main():
    print("=== Lab 3: PDF Reading Demo ===")
    print()
    
    # Read the PDF
    print("📖 Reading PDF file...")
    try:
        reader = PdfReader("1_foundations/me/Profile.pdf")
        linkedin = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                linkedin += text
        print(f"✅ PDF read successfully! Length: {len(linkedin)} characters")
        print()
        
        # Show preview of the content
        print("📄 Content Preview:")
        print("-" * 50)
        print(linkedin[:500] + "..." if len(linkedin) > 500 else linkedin)
        print("-" * 50)
        print()
        
    except Exception as e:
        print(f"❌ Error reading PDF: {e}")
        return
    
    # Read summary
    print("📝 Reading summary file...")
    try:
        with open("1_foundations/me/summary.txt", "r", encoding="utf-8") as f:
            summary = f.read()
        print(f"✅ Summary read successfully! Length: {len(summary)} characters")
        print()
        
        # Show summary
        print("📋 Summary Content:")
        print("-" * 50)
        print(summary)
        print("-" * 50)
        print()
        
    except Exception as e:
        print(f"❌ Error reading summary: {e}")
        return
    
    # Demonstrate what the chatbot would do
    print("🤖 Chatbot Simulation:")
    print("If this were a real chatbot, it would:")
    print("1. Use the LinkedIn data as context")
    print("2. Use the summary as additional context")
    print("3. Answer questions about the person's background")
    print("4. Stay in character as the person")
    print()
    
    # Interactive demo
    print("💬 Interactive Demo (type 'quit' to exit):")
    print("Ask questions about the person's background:")
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            elif not user_input:
                continue
            else:
                # Simple keyword-based responses
                if 'email' in user_input.lower() or 'contact' in user_input.lower():
                    print("Bot: Based on the LinkedIn data, the contact email is joseph.diener@icloud.com")
                elif 'linkedin' in user_input.lower():
                    print("Bot: The LinkedIn profile is at www.linkedin.com/in/josephpdiener")
                elif 'certification' in user_input.lower() or 'cert' in user_input.lower():
                    print("Bot: The person has certifications including 'Demystifying VC and Cap Tables' and 'Learn Python 3'")
                elif 'award' in user_input.lower() or 'honor' in user_input.lower():
                    print("Bot: The person received a Gold Medal Summa Cum Laude")
                elif 'name' in user_input.lower():
                    print("Bot: The person's name is Joseph Diener")
                else:
                    print("Bot: I can see information about contact details, certifications, awards, and LinkedIn profile. What specific information would you like to know?")
                    
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main() 