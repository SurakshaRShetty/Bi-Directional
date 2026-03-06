// import { useState } from "react";
// import "./HandwrittenToText.css";

// export default function HandwrittenToText() {
//   const [file, setFile] = useState(null);
//   const [result, setResult] = useState("");
//   const [loading, setLoading] = useState(false);

//   const handleConvert = async () => {
//     if (!file) {
//       alert("Please upload a file");
//       return;
//     }

//     const formData = new FormData();
//     formData.append("file", file);

//     try {
//       setLoading(true);

//       const response = await fetch("http://127.0.0.1:8000/ocr/convert", {
//         method: "POST",
//         body: formData,
//       });

//       const data = await response.json();

//       if (!response.ok) {
//         throw new Error(data.detail || "Conversion failed");
//       }

//       setResult(data.extracted_text);
//     } catch (error) {
//       alert(error.message);
//     } finally {
//       setLoading(false);
//     }
//   };

//   const handleDownload = async () => {
//     try {
//       const response = await fetch("http://127.0.0.1:8000/ocr/download-pdf", {
//         method: "POST",
//         headers: {
//           "Content-Type": "application/json",
//         },
//         body: JSON.stringify(result),
//       });

//       const data = await response.json();

//       if (!response.ok) {
//         throw new Error(data.detail || "Download failed");
//       }

//       window.open(`http://127.0.0.1:8000${data.download_url}`, "_blank");
//     } catch (error) {
//       alert(error.message);
//     }
//   };

//   return (
//     <div className="container">
//       <div className="card">
//         <h2>✍ Handwritten to Text</h2>

//         <input
//           type="file"
//           accept=".png,.jpg,.jpeg,.pdf,.txt"
//           onChange={(e) => setFile(e.target.files[0])}
//         />

//         <br />
//         <br />

//         <button onClick={handleConvert}>
//           {loading ? "Processing..." : "Convert"}
//         </button>

//         {result && (
//           <>
//             <h3 style={{ marginTop: "20px" }}>Extracted Text</h3>

//             <textarea
//               value={result}
//               onChange={(e) => setResult(e.target.value)}
//               style={{ width: "100%", height: "200px" }}
//             />

//             <br />
//             <br />

//             <button onClick={handleDownload}>Download Edited PDF</button>
//           </>
//         )}
//       </div>
//     </div>
//   );
// }
import { useState } from "react";
import "./HandwrittenToText.css";

export default function HandwrittenToText() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  // ⭐ NEW FEATURES
  const [fontSize, setFontSize] = useState(16);
  const [lineSpacing, setLineSpacing] = useState(25);
  const [margin, setMargin] = useState(50);
  const [dark, setDark] = useState(true);
  const [ruled, setRuled] = useState(false);

  const handleConvert = async () => {
    if (!file) {
      alert("Please upload a file");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setLoading(true);

      const response = await fetch("http://127.0.0.1:8000/ocr/convert", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Conversion failed");
      }

      setResult(data.extracted_text);
    } catch (error) {
      alert(error.message);
    } finally {
      setLoading(false);
    }
  };

  const handleDownload = async () => {
    try {
      const response = await fetch("http://127.0.0.1:8000/ocr/download-pdf", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },

        // ⭐ SEND SETTINGS TO BACKEND
        body: JSON.stringify({
          text: result,
          font_size: fontSize,
          line_spacing: lineSpacing,
          margin: margin,
          dark: dark,
          ruled: ruled,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Download failed");
      }

      window.open(`http://127.0.0.1:8000${data.download_url}`, "_blank");
    } catch (error) {
      alert(error.message);
    }
  };

  return (
    <div className="container">
      <div className="card">
        <h2>✍ Handwritten to Text</h2>

        <input
          type="file"
          accept=".png,.jpg,.jpeg,.pdf,.txt"
          onChange={(e) => setFile(e.target.files[0])}
        />

        <br />
        <br />

        <button onClick={handleConvert}>
          {loading ? "Processing..." : "Convert"}
        </button>

        {result && (
          <>
            <h3 style={{ marginTop: "20px" }}>Extracted Text</h3>

            <textarea
              value={result}
              onChange={(e) => setResult(e.target.value)}
              style={{ width: "100%", height: "200px" }}
            />

            {/* ⭐ NEW OPTIONS */}
            <br />
            <br />

            <div>
              Font Size
              <input
                type="number"
                value={fontSize}
                onChange={(e) => setFontSize(e.target.value)}
              />
              <br />
              <br />
              Line Spacing
              <input
                type="number"
                value={lineSpacing}
                onChange={(e) => setLineSpacing(e.target.value)}
              />
              <br />
              <br />
              Margin
              <input
                type="number"
                value={margin}
                onChange={(e) => setMargin(e.target.value)}
              />
              <br />
              <br />
              <label>
                <input
                  type="checkbox"
                  checked={dark}
                  onChange={() => setDark(!dark)}
                />
                Dark Ink
              </label>
              <br />
              <br />
              <label>
                <input
                  type="checkbox"
                  checked={ruled}
                  onChange={() => setRuled(!ruled)}
                />
                Ruled Paper
              </label>
            </div>

            <br />
            <br />

            <button onClick={handleDownload}>Download Edited PDF</button>
          </>
        )}
      </div>
    </div>
  );
}
