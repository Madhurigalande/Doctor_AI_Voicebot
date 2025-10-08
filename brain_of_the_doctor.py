# if you dont use pipenv uncomment the following:
from dotenv import load_dotenv
load_dotenv()

#Step1: Setup GROQ API key
import os

GROQ_API_KEY=os.environ.get("GROQ_API_KEY")

#Step2: Convert image to required format
import base64


image_path="Acene-image.jpg"

def encode_image(image_path):   
    image_file=open(image_path, "rb")
    return base64.b64encode(image_file.read()).decode('utf-8')

#Step3: Setup Multimodal LLM 
from groq import Groq

query="Is there something wrong with my face?"
#model = "meta-llama/llama-4-maverick-17b-128e-instruct"
model="meta-llama/llama-4-scout-17b-16e-instruct"
#model = "meta-llama/llama-4-scout-17b-16e-instruct"
#model="llama-3.2-90b-vision-preview" #Deprecated

def analyze_image_with_query(query, model, encoded_image):
    client=Groq()  
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text", 
                    "text": query
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{encoded_image}",
                    },
                },
            ],
        }]
    chat_completion=client.chat.completions.create(
        messages=messages,
        model=model
    )

    return chat_completion.choices[0].message.content
# Add this at the VERY END of your file:

if __name__ == "__main__":
    print("🚀 Starting Doctor AI analysis...")
    
    # Check if GROQ API key is loaded
    if not GROQ_API_KEY:
        print("❌ ERROR: GROQ_API_KEY not found in environment variables!")
        print("   Make sure your .env file contains: GROQ_API_KEY=your_actual_key_here")
        exit(1)
    
    # Check if image file exists
    if not os.path.exists(image_path):
        print(f"❌ ERROR: Image file '{image_path}' not found!")
        print("   Please make sure the image file exists in the current directory")
        exit(1)
    
    print(f"📷 Analyzing image: {image_path}")
    print(f"❓ Question: {query}")
    print(f"🤖 Using model: {model}")
    
    try:
        # Encode the image
        print("🔄 Encoding image...")
        encoded_image = encode_image(image_path)
        
        # Analyze the image
        print("🔍 Analyzing with GROQ API...")
        result = analyze_image_with_query(query, model, encoded_image)
        
        # Print the result
        print("\n" + "="*50)
        print("🩺 DOCTOR AI ANALYSIS RESULT:")
        print("="*50)
        print(result)
        print("="*50)
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        print("💡 Tips: Check your API key and internet connection")