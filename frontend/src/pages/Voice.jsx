import { useState, useRef } from "react";

export default function Voice() {
  const [text, setText] = useState("");
  const [mode, setMode] = useState("text");
  const [isListening, setIsListening] = useState(false);

  const [selectedFont, setSelectedFont] = useState("patrick");
  const [fontSize, setFontSize] = useState(16);
  const [lineSpacing, setLineSpacing] = useState(25);
  const [margin, setMargin] = useState(50);
  const [letterSpacing, setLetterSpacing] = useState(0);
  const [dark, setDark] = useState(true);
  const [ruled, setRuled] = useState(false);

  const recognitionRef = useRef(null);

  const startListening = () => {
    if (!("webkitSpeechRecognition" in window)) {
      alert("Speech Recognition not supported in this browser.");
      return;
    }

    const recognition = new window.webkitSpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.lang = "en-IN";

    recognition.onresult = (event) => {
      let transcript = "";
      for (let i = 0; i < event.results.length; i++) {
        transcript += event.results[i][0].transcript;
      }
      setText(transcript);
    };

    recognition.start();
    recognitionRef.current = recognition;
    setIsListening(true);
  };

  const stopListening = () => {
    recognitionRef.current.stop();
    setIsListening(false);
  };
  const handleConvert = async () => {
    if (!text.trim()) {
      alert("No text available");
      return;
    }

    const formData = new FormData();
    formData.append("text", text);

    // TEXT MODE
    // TEXT MODE
    if (mode === "text") {
      formData.append("font_name", "Helvetica");
      formData.append("font_size", Number(fontSize));
      formData.append("line_spacing", Number(lineSpacing));
      formData.append("margin", Number(margin));
      formData.append("letter_spacing", Number(letterSpacing));
      formData.append("jitter", 0);
      formData.append("dark", dark);
      formData.append("ruled", ruled);
    }

    // HANDWRITING MODE
    else {
      formData.append("font_name", selectedFont);
      formData.append("font_size", Number(fontSize));
      formData.append("line_spacing", Number(lineSpacing));
      formData.append("margin", Number(margin));
      formData.append("letter_spacing", Number(letterSpacing));
      formData.append("jitter", 0.8);
      formData.append("dark", dark);
      formData.append("ruled", ruled);
    }

    const token = localStorage.getItem("access_token");

    const response = await fetch("http://127.0.0.1:8000/handwriting/convert", {
      method: "POST",
      headers: {
        Authorization: "Bearer " + token,
      },
      body: formData,
    });

    if (!response.ok) {
      alert("Conversion failed");
      return;
    }

    const data = await response.json();

    window.open("http://127.0.0.1:8000" + data.download_url);
  };
  return (
    <div style={{ padding: "40px" }}>
      <h2>🎤 Voice to Text / Handwriting</h2>
      <button onClick={isListening ? stopListening : startListening}>
        {isListening ? "⏹ Stop" : "🎤 Start"}
      </button>
      <br />
      <br />
      <textarea
        rows="6"
        cols="70"
        value={text}
        onChange={(e) => setText(e.target.value)}
        placeholder="Speech will appear here..."
      />
      <br />
      <br />
      <label>
        <input
          type="radio"
          checked={mode === "text"}
          onChange={() => setMode("text")}
        />
        Text
      </label>
      <label style={{ marginLeft: "20px" }}>
        <input
          type="radio"
          checked={mode === "handwriting"}
          onChange={() => setMode("handwriting")}
        />
        Handwriting
      </label>
      <br />
      <br />
      {mode === "handwriting" && (
        <>
          <select
            value={selectedFont}
            onChange={(e) => setSelectedFont(e.target.value)}
          >
            <option value="patrick">Patrick</option>
            <option value="caveat">Caveat</option>
            <option value="indie">Indie</option>
          </select>

          <br />
          <br />
        </>
      )}
      Font Size:
      <input
        type="number"
        value={fontSize}
        onChange={(e) => setFontSize(e.target.value)}
      />
      <br />
      <br />
      Line Spacing:
      <input
        type="number"
        value={lineSpacing}
        onChange={(e) => setLineSpacing(e.target.value)}
      />
      <br />
      <br />
      Margin:
      <input
        type="number"
        value={margin}
        onChange={(e) => setMargin(e.target.value)}
      />
      <br />
      <br />
      Letter Spacing:
      <input
        type="number"
        value={letterSpacing}
        onChange={(e) => setLetterSpacing(e.target.value)}
      />
      <br />
      <br />
      Dark Ink:
      <input
        type="checkbox"
        checked={dark}
        onChange={(e) => setDark(e.target.checked)}
      />
      <br />
      <br />
      Ruled Paper:
      <input
        type="checkbox"
        checked={ruled}
        onChange={(e) => setRuled(e.target.checked)}
      />
      <br />
      <br />
      <button onClick={handleConvert}>Download PDF</button>
    </div>
  );
}
