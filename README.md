# 🤖 My Smart Desktop Assistant (Jarvis's Little Brother)

this is my first project !!

Hey there! This is a personal voice-controlled desktop assistant that I built from scratch using Python. Instead of using complex and heavy setups, I wanted to create something lightweight that can actually make life easier by automating daily tasks through simple voice commands.


---

## 💡 Why I Built This (The Real Story)
Most beginners stick to basic command-line calculators or text games. I wanted to build something that bridges the gap between **code and reality**. 
The goal was simple: talk to my laptop, and make it do things without touching the keyboard. 

---

## 🔥 Cool Things It Can Do (Features)

* 🗣️ **Natural Responses:** It speaks back in a clean Indian/Hindi accent (No robotic American or British robotic voice!), thanks to Google Cloud's Text-to-Speech API.
* ⏰ **Live Timekeeping:** Ask "time kya hua?" or "what's the clock?" and it calculates the exact local system time on the fly.
* 🌐 **Smart Browser Search:** Say *"Search Machine Learning on Google"* and it automatically handles the URL routing to open your exact search query.
* 📚 **Instant Knowledge:** Say *"Wikipedia Shah Rukh Khan"* and it fetches a crisp, 2-sentence summary right onto the screen and reads it aloud.
* 🎵 **Direct YouTube Autoplay:** This is my favorite feature. Say *"Play bairan song"* and it doesn't just search—it automatically opens the browser and **plays the top video directly** without any manual clicks.

---

## 🛠️ The Tech Behind It

I kept the stack minimal but efficient:
* **Python** (The core logic)
* **SpeechRecognition** (To capture and decode raw microphone audio input)
* **gTTS (Google Text-to-Speech)** (Cloud-based natural voice synthesis)
* **PyWhatKit & Webbrowser** (For seamless browser automation and media playback)
* **Wikipedia API** (For quick data scraping)

---

## 💻 Want to Run it Locally?

### 1. Prerequisites
Make sure you have Python installed on your system. 

### 2. Install Dependencies
Clone this folder, open your terminal inside the project directory, and run this single command to install all the required toolkits:
```bash
pip install -r requirements.txt

3. Fire it Up!
Run the main script and start speaking:

python main.py
