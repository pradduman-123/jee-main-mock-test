function startTimer(seconds) {
    const timer = document.getElementById("timer");
    setInterval(() => {
        let h = Math.floor(seconds / 3600);
        let m = Math.floor((seconds % 3600) / 60);
        let s = seconds % 60;
        timer.innerHTML = `${h}:${m}:${s}`;
        if (seconds > 0) seconds--;
    }, 1000);
}
