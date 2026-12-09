
function getBrowser () {

    const connection = navigator.connection

    return {

        browser: {
            userAgent: navigator.userAgent,
            language: navigator.language,
            languages: navigator.languages,
            cookies: navigator.cookieEnabled,
            platform: navigator.userAgentData?.platform ?? null
        },

        hardware: {
            cpu: navigator.hardwareConcurrency,
            ram: navigator.deviceMemory ?? null,
            touchPoints: navigator.maxTouchPoints
        },

        screen: {
            width: window.screen.width,
            height: window.screen.height,
            pixelRatio: window.devicePixelRatio,
            orientation: window.screen.orientation?.type
        },

        network: {
            online: navigator.onLine,
            type: connection?.type ?? null,
            effectiveType: connection?.effectiveType ?? null,
            downlink: connection?.downlink ?? null,
            rtt: connection?.rtt ?? null
        },

        regional: {
            timezone: Intl.DateTimeFormat().resolvedOptions().timeZone,
            locale: Intl.DateTimeFormat().resolvedOptions().locale
        }

    }

}

export default getBrowser
