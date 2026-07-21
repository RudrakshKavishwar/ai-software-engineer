const API_BASE_URL = '/api/weather';

document.addEventListener('DOMContentLoaded', function() {
    const searchForm = document.getElementById('search-form');
    const locationInput = document.getElementById('location-input');
    const weatherDisplay = document.getElementById('weather-display');
    const loadingIndicator = document.getElementById('loading-indicator');
    const errorDisplay = document.getElementById('error-display');

    searchForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        const location = locationInput.value.trim();
        
        if (!location) {
            showError('Please enter a location');
            return;
        }

        try {
            showLoading();
            clearError();
            const weatherData = await fetchWeather(location);
            displayWeather(weatherData);
        } catch (error) {
            showError(error.message || 'Failed to fetch weather data');
        } finally {
            hideLoading();
        }
    });

    async function fetchWeather(location) {
        const response = await fetch(`${API_BASE_URL}?location=${encodeURIComponent(location)}`);
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Weather data not found');
        }

        return await response.json();
    }

    function displayWeather(data) {
        weatherDisplay.innerHTML = `
            <div class="weather-card">
                <h2>${data.location}</h2>
                <div class="weather-main">
                    <img src="/static/icons/${data.icon}.png" alt="${data.condition}">
                    <span class="temperature">${data.temperature}°C</span>
                </div>
                <div class="weather-details">
                    <p>Condition: ${data.condition}</p>
                    <p>Humidity: ${data.humidity}%</p>
                    <p>Wind: ${data.wind_speed} km/h</p>
                </div>
            </div>
        `;
    }

    function showLoading() {
        loadingIndicator.style.display = 'block';
        weatherDisplay.style.display = 'none';
    }

    function hideLoading() {
        loadingIndicator.style.display = 'none';
        weatherDisplay.style.display = 'block';
    }

    function showError(message) {
        errorDisplay.textContent = message;
        errorDisplay.style.display = 'block';
        weatherDisplay.style.display = 'none';
    }

    function clearError() {
        errorDisplay.textContent = '';
        errorDisplay.style.display = 'none';
    }
});