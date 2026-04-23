document.addEventListener('DOMContentLoaded', () => {
    // Language selector logic
    const languageSelect = document.getElementById('language-select');
    if (languageSelect) {
        languageSelect.addEventListener('change', async (event) => {
            const selectedLanguage = event.target.value;
            try {
                const response = await fetch('/set_language', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ language: selectedLanguage }),
                });

                if (response.ok) {
                    window.location.reload();
                } else {
                    console.error('Failed to change language');
                }
            } catch (error) {
                console.error('Error changing language:', error);
            }
        });
    }

    // Authentication page logic
    const emailForm = document.getElementById('email-form');
    const otpForm = document.getElementById('otp-form');
    const emailInputSection = document.getElementById('email-input-section');
    const otpInputSection = document.getElementById('otp-input-section');
    const resendOtpLink = document.getElementById('resend-otp-link');

    if (emailForm) {
        emailForm.addEventListener('submit', function(event) {
            event.preventDefault(); // Prevent default form submission

            // In a real application, you would send an AJAX request here to send the OTP
            // On success, hide email section and show OTP section
            emailInputSection.style.display = 'none';
            otpInputSection.style.display = 'block';

            // You might also want to store the email temporarily to send with OTP verification
            // const email = emailForm.querySelector('input[name="email"]').value;
            // console.log('OTP sent to:', email);
        });
    }

    if (otpForm) {
        otpForm.addEventListener('submit', function(event) {
            event.preventDefault(); // Prevent default form submission

            // In a real application, you would send an AJAX request here to verify the OTP
            // const otp = otpForm.querySelector('input[name="otp"]').value;
            // console.log('Verifying OTP:', otp);

            // On successful verification, redirect or log in the user
            // For now, just log
            console.log('OTP verification submitted.');
        });
    }

    if (resendOtpLink) {
        resendOtpLink.addEventListener('click', function(event) {
            event.preventDefault();
            // In a real application, send an AJAX request to resend OTP
            console.log('Resending OTP...');
            alert('OTP has been re-sent!');
        });
    }
});