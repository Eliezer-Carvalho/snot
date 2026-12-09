
function getGeolocation ({setGeolocation, setError}) {

    if (!navigator.geolocation) {

        setError ("Geolocation não suportada")
        return

    }

    navigator.geolocation.getCurrentPosition (

        (position) => {

            setGeolocation ({

                latitude: position.coords.latitude,
                longitude: position.coords.longitude,
                accuracy: position.coords.accuracy,
                altitude: position.coords.altitude,
                altitudeAccuracy: position.coords.altitudeAccuracy,
                speed: position.coords.speed,
                heading: position.coords.heading,
                timestamp: position.timestamp

            })

        },

        (error) => {

            setError (error.message)

        },

        {
            enableHighAccuracy: true,
            timeout: 10000,
            maximumAge: 0
        }

    )

}

export default getGeolocation
