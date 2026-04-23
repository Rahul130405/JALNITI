document.addEventListener('DOMContentLoaded', () => {
    // Rainfall Chart
    const ctx = document.getElementById('rainfall-chart').getContext('2d');
    let rainfallChart;

    function updateChart() {
        fetch('/rainfall_data')
            .then(response => response.json())
            .then(data => {
                if (rainfallChart) {
                    rainfallChart.destroy();
                }
                rainfallChart = new Chart(ctx, {
                    type: 'bar',
                    data: {
                        labels: data.labels,
                        datasets: [{
                            label: translations[localStorage.getItem('selectedLanguage') || 'en'].averageRainfall,
                            data: data.values,
                            backgroundColor: 'rgba(75, 192, 192, 0.7)',
                            borderColor: 'rgba(75, 192, 192, 1)',
                            borderWidth: 1
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        scales: {
                            y: {
                                beginAtZero: true,
                                title: {
                                    display: true,
                                    text: 'Rainfall (mm)'
                                }
                            },
                            x: {
                                title: {
                                    display: true,
                                    text: 'District'
                                }
                            }
                        },
                        animation: {
                            duration: 1500,
                            easing: 'easeInOutQuart'
                        },
                        plugins: {
                            legend: {
                                display: true,
                                position: 'top',
                            },
                            tooltip: {
                                mode: 'index',
                                intersect: false,
                            }
                        }
                    }
                });
            });
    }

    // Chatbot functionality
    const chatInput = document.getElementById('user-message');
    const chatSendBtn = document.getElementById('send-button');
    const chatMessages = document.querySelector('.chat-messages');

    // Function to send message
    function sendMessage(message) {
        if (message.trim() !== '') {
            // Display user message
            const userMessageDiv = document.createElement('div');
            userMessageDiv.classList.add('chat-message', 'user-message');
            userMessageDiv.textContent = `You: ${message}`;
            chatMessages.appendChild(userMessageDiv);

            // Send message to Flask backend for OpenAI response
            fetch('/chatbot_response', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message }),
            })
            .then(response => response.json())
            .then(data => {
                const botMessageDiv = document.createElement('div');
                botMessageDiv.classList.add('chat-message', 'bot-message');
                if (data.error) {
                    botMessageDiv.textContent = `Bot: Error: ${data.error}`;
                } else {
                    botMessageDiv.textContent = `Bot: ${data.response}`;
                    speakText(data.response); // Speak the bot's response
                }
                chatMessages.appendChild(botMessageDiv);
                chatMessages.scrollTop = chatMessages.scrollHeight;
            })
            .catch(error => {
                console.error('Error fetching bot response:', error);
                const botMessageDiv = document.createElement('div');
                botMessageDiv.classList.add('chat-message', 'bot-message');
                botMessageDiv.textContent = 'Bot: Sorry, I am having trouble connecting to the AI.';
                chatMessages.appendChild(botMessageDiv);
                chatMessages.scrollTop = chatMessages.scrollHeight;
            });

            chatInput.value = '';
        }
    }

    // Text-to-Speech function
    function speakText(text) {
        if ('speechSynthesis' in window) {
            const utterance = new SpeechSynthesisUtterance(text);
            utterance.lang = document.body.dataset.currentLanguage || 'en-US'; // Set language dynamically
            utterance.onend = () => {
                // Optional: Do something when speech ends
            };
            utterance.onerror = (event) => {
                console.error('Speech synthesis error:', event);
            };
            window.speechSynthesis.speak(utterance);
        } else {
            console.warn('Speech synthesis not supported in this browser.');
        }
    }

    chatSendBtn.addEventListener('click', () => {
        sendMessage(chatInput.value);
    });

    chatInput.addEventListener('keypress', (event) => {
        if (event.key === 'Enter') {
            event.preventDefault(); // Prevent default form submission
            sendMessage(chatInput.value);
        }
    });

    // Initial updates
    updateChart();
});