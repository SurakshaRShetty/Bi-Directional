import { useState } from "react";

export default function HandwrittenToText() {
  const [file, setFile] = useState(null);
  const [downloadUrl, setDownloadUrl] = useState("");

  const handleConvert = async () => {
    if (!file) {
      alert("Please upload a file");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    const token = localStorage.getItem("access_token");

    try {
      const response = await fetch(
        "http://localhost:8000/ocr/convert",

        {
          method: "POST",
          headers: {
            Authorization: "Bearer " + token,
          },
          body: formData,
        },
      );

      if (!response.ok) {
        const error = await response.json();
        alert(error.detail);
        return;
      }

      const data = await response.json();
      setDownloadUrl(data.download_url);
    } catch (err) {
      console.error(err);
      alert("Server error");
    }
  };

  return (
    <div style={{ padding: "40px" }}>
      <h2>✍ Handwritten → Text</h2>

      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <br />
      <br />

      <button onClick={handleConvert}>Convert</button>

      {downloadUrl && (
        <div style={{ marginTop: "20px" }}>
          <a href={`http://localhost:8000${downloadUrl}`} download>
            Download Text File
          </a>
        </div>
      )}
    </div>
  );
}
