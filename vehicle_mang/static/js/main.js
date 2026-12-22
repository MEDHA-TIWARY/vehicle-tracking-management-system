// Main JavaScript for Vehicle Tracking System

// Function to confirm delete action
function confirmDelete(message) {
    return confirm(message || 'Are you sure you want to delete this item?');
}

// Function to show/hide sidebar
function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    if (sidebar) {
        sidebar.classList.toggle('active');
    }
}

// Function to format date
function formatDate(date) {
    const options = { year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' };
    return new Date(date).toLocaleDateString('en-US', options);
}

// Function to fetch vehicle locations
async function fetchLocations(vehicleNo) {
    try {
        const response = await fetch(`/api/get-locations/${vehicleNo}`);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error fetching locations:', error);
        return [];
    }
}

// Function to add location via API
async function addLocation(vehicleNo, latitude, longitude) {
    try {
        const response = await fetch('/api/add-location', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                vehicle_no: vehicleNo,
                latitude: latitude,
                longitude: longitude
            })
        });
        const data = await response.json();
        return data;
    } catch (error) {
        console.error('Error adding location:', error);
        return { success: false, message: 'Error adding location' };
    }
}

// Function to get geolocation
function getCurrentLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                const lat = position.coords.latitude;
                const lon = position.coords.longitude;
                console.log(`Current Location: Latitude=${lat}, Longitude=${lon}`);
                return { latitude: lat, longitude: lon };
            },
            function(error) {
                console.error('Error getting location:', error);
                return null;
            }
        );
    } else {
        console.log('Geolocation is not supported by this browser');
        return null;
    }
}

// Function to generate random coordinates for demo
function getRandomCoordinates() {
    const minLat = 20.5937;
    const maxLat = 28.2232;
    const minLon = 68.1937;
    const maxLon = 97.4025;
    
    const latitude = (Math.random() * (maxLat - minLat) + minLat).toFixed(4);
    const longitude = (Math.random() * (maxLon - minLon) + minLon).toFixed(4);
    
    return {
        latitude: parseFloat(latitude),
        longitude: parseFloat(longitude)
    };
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    // Add any initialization code here
    console.log('Vehicle Tracking System initialized');
});

// Function to display notifications
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type}`;
    notification.textContent = message;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(notification, container.firstChild);
        
        // Auto remove after 5 seconds
        setTimeout(() => {
            notification.remove();
        }, 5000);
    }
}

// Export functions for use in other modules
window.trackingSystem = {
    confirmDelete,
    toggleSidebar,
    formatDate,
    fetchLocations,
    addLocation,
    getCurrentLocation,
    getRandomCoordinates,
    showNotification
};
