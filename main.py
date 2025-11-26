from data_collector import fetch_nepse_data
from predictor import train_model, predict
from voice_interface import speak, listen
from gui import launch_gui

def main():
    print("Starting AI Agent...")
    speak("Welcome to the Nepal Stock AI agent.")
    query = listen()
    print(f"You said: {query}")

    data = fetch_nepse_data()
    model = train_model(data)
    
    # Example prediction
    input_data = [0.5, 0.7]  # Replace with actual input
    result = predict(model, input_data)
    print(f"Prediction: {result}")
    speak(f"My prediction is {result}")

    launch_gui()

if __name__ == "__main__":
    main()
