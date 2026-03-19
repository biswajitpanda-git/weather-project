import { useState } from "react";

function App() {
  const [property, setProperty] = useState("temperature");
  const [description, setDescription] = useState("");
  const [result, setResult] = useState("");
  const [useLangServe, setUseLangServe] = useState(true);

  const extract = async () => {
    const url = useLangServe
      ? "http://localhost:8000/weather/invoke"
      : "http://localhost:9000/weather";

    const payload = useLangServe
      ? { input: { weather_property: property, weather_description: description } }
      : { weather_property: property, weather_description: description };

    try {
      const res = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });

      const data = await res.json();
      setResult(useLangServe ? data.output : data.result);

    } catch (err) {
      setResult("❌ Cannot connect to backend. Start your FastAPI server.");
    }
  };

  return (
    <div style={{ maxWidth: "600px", margin: "auto", padding: "20px" }}>
      <h1>🌤️ Weather Property Extractor (Gemini)</h1>

      <label>Choose Property:</label>
      <select 
        value={property} 
        onChange={(e) => setProperty(e.target.value)}
        style={{ width: "100%", padding: "10px" }}
      >
        <option value="temperature">Temperature</option>
        <option value="humidity">Humidity</option>
        <option value="rainfall">Rainfall</option>
      </select>

      <textarea
        rows="6"
        placeholder="Enter weather description..."
        style={{ width: "100%", marginTop: "15px", padding: "10px" }}
        value={description}
        onChange={(e) => setDescription(e.target.value)}
      />

      <label style={{ display: "block", marginTop: "15px" }}>
        <input
          type="checkbox"
          checked={useLangServe}
          onChange={() => setUseLangServe(!useLangServe)}
        />
        Use LangServe Backend (port 8000)
      </label>

      <button
        onClick={extract}
        style={{
          width: "100%",
          padding: "12px",
          marginTop: "15px",
          backgroundColor: "#2563eb",
          color: "white",
          border: "none",
          borderRadius: "6px",
          cursor: "pointer"
        }}
      >
        Extract Weather Property
      </button>

      <h2 style={{ marginTop: "20px" }}>Result:</h2>
      <p style={{ fontSize: "18px" }}>{result}</p>
    </div>
  );
}

export default App;