import { useState } from "react";
import "./HandwritingUI.css";

export default function TextToHandwriting() {
  const [text, setText] = useState("");
  const [file, setFile] = useState(null);
  const [selectedFont, setSelectedFont] = useState("patrick");

  const [fontSize, setFontSize] = useState(20);
  const [lineSpacing, setLineSpacing] = useState(28);
  const [margin, setMargin] = useState(50);
  const [jitter, setJitter] = useState(0.8);
  const [letterSpacing, setLetterSpacing] = useState(-0.3);
  const [dark, setDark] = useState(true);
  const [ruled, setRuled] = useState(false);

  const handleConvert = async () => {
    if (!text.trim() && !file) {
      alert("Please enter text or upload a file");
      return;
    }

    const formData = new FormData();
    formData.append("mode", "handwriting");

    if (file) {
      formData.append("file", file);
    } else {
      formData.append("text", text);
    }

    formData.append("font_name", selectedFont);
    formData.append("font_size", fontSize);
    formData.append("line_spacing", lineSpacing);
    formData.append("margin", margin);
    formData.append("jitter", jitter);
    formData.append("letter_spacing", letterSpacing);
    formData.append("dark", dark);
    formData.append("ruled", ruled);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/handwriting/convert",
        {
          method: "POST",
          body: formData,
        },
      );

      const data = await response.json();

      if (!response.ok) {
        alert(data.detail);
        return;
      }

      window.open(`http://127.0.0.1:8000${data.download_url}`);
    } catch (error) {
      alert("Conversion failed");
    }
  };

  return (
    <div className="hw-container">
      <div className="hw-card">
        <h2>✍ Text → Handwriting</h2>

        <textarea
          placeholder="Type your text here..."
          value={text}
          onChange={(e) => setText(e.target.value)}
        />

        <input
          type="file"
          accept=".txt,.pdf"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <div className="hw-controls">
          <select
            value={selectedFont}
            onChange={(e) => setSelectedFont(e.target.value)}
          >
            <option value="patrick">Patrick</option>
            <option value="caveat">Caveat</option>
            <option value="indie">Indie</option>
            <option value="shadows">Shadows</option>
            <option value="dancing">Dancing</option>
            <option value="gloria">Gloria</option>
            <option value="architects">Architects</option>
            <option value="kalam">Kalam</option>
            <option value="homemade">Homemade</option>
          </select>

          <div>
            <label>Font Size</label>
            <input
              type="number"
              value={fontSize}
              onChange={(e) => setFontSize(e.target.value)}
            />
          </div>

          <div>
            <label>Line Spacing</label>
            <input
              type="number"
              value={lineSpacing}
              onChange={(e) => setLineSpacing(e.target.value)}
            />
          </div>

          <div>
            <label>Margin</label>
            <input
              type="number"
              value={margin}
              onChange={(e) => setMargin(e.target.value)}
            />
          </div>

          <div>
            <label>Jitter</label>
            <input
              type="number"
              step="0.1"
              value={jitter}
              onChange={(e) => setJitter(e.target.value)}
            />
          </div>

          <div>
            <label>Letter Spacing</label>
            <input
              type="number"
              step="0.1"
              value={letterSpacing}
              onChange={(e) => setLetterSpacing(e.target.value)}
            />
          </div>

          <label>
            <input
              type="checkbox"
              checked={dark}
              onChange={() => setDark(!dark)}
            />
            Dark Ink
          </label>

          <label>
            <input
              type="checkbox"
              checked={ruled}
              onChange={() => setRuled(!ruled)}
            />
            Ruled Paper
          </label>
        </div>

        <button onClick={handleConvert}>Convert to Handwriting PDF</button>
      </div>
    </div>
  );
}
