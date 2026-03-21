function WeatherCard({ weather }) {
  if (!weather) return null;

  return (
    <div className="weather-card">
      <h2>{weather.city}</h2>
      <p><strong>Temperature:</strong> {weather.temperature} °C</p>
      <p><strong>Humidity:</strong> {weather.humidity}%</p>
      <p><strong>Wind Speed:</strong> {weather.wind_speed} m/s</p>
      <p><strong>Condition:</strong> {weather.description}</p>
    </div>
  );
}

export default WeatherCard;