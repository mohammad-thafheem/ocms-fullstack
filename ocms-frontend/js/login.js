document.getElementById('loginForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const errorMessage = document.getElementById('error-message');
    const submitBtn = document.getElementById('submitBtn');

   
    submitBtn.innerText = "Authenticating...";
    submitBtn.disabled = true;
    errorMessage.style.display = 'none';

    try {
        const response = await fetch('http://127.0.0.1:8000/api/auth/login/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email: email, password: password })
        });

        const data = await response.json();

        if (response.ok) {
            localStorage.setItem('access_token', data.access);
            localStorage.setItem('refresh_token', data.refresh);
            
            
            window.location.href = 'dashboard.html'; 
        } else {
            errorMessage.innerText = "Invalid credentials. Please try again.";
            errorMessage.style.display = 'block';
            submitBtn.innerText = "Sign In";
            submitBtn.disabled = false;
        }
    } catch (error) {
        errorMessage.innerText = "Server is offline. Check Django/Redis.";
        errorMessage.style.display = 'block';
        submitBtn.innerText = "Sign In";
        submitBtn.disabled = false;
    }
});