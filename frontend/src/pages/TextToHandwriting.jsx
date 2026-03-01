import { useState } from "react";

export default function TextToHandwriting() {
  const [text, setText] = useState("");
  const [file, setFile] = useState(null);
  const [selectedFont, setSelectedFont] = useState("patrick");

  const [fontSize, setFontSize] = useState(16);
  const [lineSpacing, setLineSpacing] = useState(25);
  const [margin, setMargin] = useState(50);
  const [jitter, setJitter] = useState(1);
  const [letterSpacing, setLetterSpacing] = useState(0);
  const [dark, setDark] = useState(true);
  const [ruled, setRuled] = useState(false);

  const handleConvert = async () => {
    if (!text.trim() && !file) {
      alert("Please enter text or upload a file");
      return;
    }

    const formData = new FormData();

    // 🔥 IMPORTANT LINE (THIS FIXES YOUR ISSUE)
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

    const token = localStorage.getItem("access_token");

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/handwriting/convert",
        {
          method: "POST",
          headers: {
            Authorization: "Bearer " + token,
          },
          body: formData,
        },
      );

      if (!response.ok) {
        const err = await response.json();
        alert(err.detail);
        return;
      }

      const data = await response.json();
      window.open(`http://127.0.0.1:8000${data.download_url}`);
    } catch (error) {
      alert("Conversion failed");
    }
  };

  return (
    <div style={{ padding: "40px" }}>
      <h2>📝 Text → Handwritten</h2>
      <textarea
        rows="6"
        cols="60"
        placeholder="Enter text here..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <br />
      <br />
      <input
        type="file"
        accept=".txt,.pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />
      <br />
      <br />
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
      Jitter:
      <input
        type="number"
        value={jitter}
        onChange={(e) => setJitter(e.target.value)}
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
      <button onClick={handleConvert}>Convert to PDF</button>
    </div>
  );
}
