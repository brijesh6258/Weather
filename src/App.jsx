import { useState } from "react";
import WeatherForm from "../Frontend/Components/WeatherForm";
import WeatherCard from "../Frontend/Components/WeatherCard";
import { getWeatherByCity } from "../Frontend/Service/WeatherApi";
import "./App.css";

function App() {
  const [weather, setWeather] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSearch = async (city) => {
    try {
      setLoading(true);
      setError("");
      const data = await getWeatherByCity(city);
      setWeather(data);
    } catch (err) {
      setWeather(null);
      setError("City not found or server error");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <h1>Weather App</h1>
      <WeatherForm onSearch={handleSearch} />

      {loading && <p>Loading...</p>}
      {error && <p className="error">{error}</p>}
      <WeatherCard weather={weather} />
    </div>
  );
}

export default App;