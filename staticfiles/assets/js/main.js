
        /* ======================================== 
        Slider pure js  -  Teve um erro ao abrir o menu em outras paginas fique atento a essa função 
        ======================================== */
        const slider = document.querySelector('.user-ad-slider');

        if (slider) { // Verifica se o elemento existe antes de adicionar eventos
            let isDown = false;
            let startX;
            let scrollLeft;

            slider.addEventListener('mousedown', (e) => {
                isDown = true;
                slider.classList.add('active');
                startX = e.pageX - slider.offsetLeft;
                scrollLeft = slider.scrollLeft;
            });
            slider.addEventListener('mouseleave', () => {
                isDown = false;
                slider.classList.remove('active');
            });
            slider.addEventListener('mouseup', () => {
                isDown = false;
                slider.classList.remove('active');
            });
            slider.addEventListener('mousemove', (e) => {
                if (!isDown) return;
                e.preventDefault();
                const x = e.pageX - slider.offsetLeft;
                const walk = (x - startX) * 3; // Ajuste para maior ou menor sensibilidade
                slider.scrollLeft = scrollLeft - walk;
            });
        }

        /* ======================================== 
        back to top
        ======================================== */
        const backToTopButton = document.getElementById('backToTop');

        window.addEventListener('scroll', () => {
            if (window.scrollY > 300) {
                backToTopButton.style.display = 'flex';
            } else {
                backToTopButton.style.display = 'none';
            }
        });

        backToTopButton.addEventListener('click', (e) => {
            e.preventDefault();
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });

        /* ======================================== 
        Show menu
        ======================================== */ 
        document.addEventListener('DOMContentLoaded', function() {
            const menuIcon = document.querySelector('.menu-icon');
            const closeIcon = document.querySelector('.close');
            const showMenu = document.querySelector('.show-menu');

            menuIcon.addEventListener('click', function() {
                showMenu.classList.add('open'); // Abre o menu ao clicar no ícone
            });

            closeIcon.addEventListener('click', function() {
                showMenu.classList.remove('open'); // Fecha o menu ao clicar no botão de fechar
            });
        });

        /* ======================================== 
        Modals
        ======================================== */
        document.addEventListener('DOMContentLoaded', function() {
            console.group("Debugging Modals");

            // ========== Modal Sign In ==========
            (function setupSignInModal() {
                console.group("Sign In Modal Setup");

                const openSignInModalBtn = document.getElementById('openSignInModal');
                const signInModal = document.getElementById('signInModal');
                const closeSignInModalBtn = signInModal ? signInModal.querySelector('.close-btn') : null;

                if (!openSignInModalBtn || !signInModal) {
                    console.error("Sign In modal or button not found!");
                    console.groupEnd();
                    return;
                }

                openSignInModalBtn.addEventListener('click', function(e) {
                    e.preventDefault();
                    console.log("Opening Sign In modal...");
                    signInModal.style.display = 'block';
                    signInModal.querySelector('.modal-content').style.animation = 'slideDown 1s forwards';
                });

                if (closeSignInModalBtn) {
                    closeSignInModalBtn.addEventListener('click', function() {
                        console.log("Closing Sign In modal...");
                        signInModal.querySelector('.modal-content').style.animation = 'fadeOut 1s forwards';
                        setTimeout(function() {
                            signInModal.style.display = 'none';
                        }, 1000);
                    });
                }

                console.groupEnd();
            })();

            // ========== Modal Sign Up ==========
            (function setupSignUpModal() {
                console.group("Sign Up Modal Setup");

                const openSignUpModalBtn = document.getElementById('openSignUpModal');
                const signUpModal = document.getElementById('signUpModal');
                const closeSignUpModalBtn = signUpModal ? signUpModal.querySelector('.close-btn') : null;

                if (!openSignUpModalBtn || !signUpModal) {
                    console.error("Sign Up modal or button not found!");
                    console.groupEnd();
                    return;
                }

                openSignUpModalBtn.addEventListener('click', function(e) {
                    e.preventDefault();
                    console.log("Opening Sign Up modal...");
                    signUpModal.style.display = 'block';
                    signUpModal.querySelector('.modal-content').style.animation = 'slideDown 1s forwards';
                });

                if (closeSignUpModalBtn) {
                    closeSignUpModalBtn.addEventListener('click', function() {
                        console.log("Closing Sign Up modal...");
                        signUpModal.querySelector('.modal-content').style.animation = 'fadeOut 1s forwards';
                        setTimeout(function() {
                            signUpModal.style.display = 'none';
                        }, 1000);
                    });
                }

                console.groupEnd();
            })();

            // ========== Modal Filter Search ==========
            (function setupFilterSearchModal() {
                console.group("Filter Search Modal Setup");

                const openFilterSearchModalBtn = document.getElementById('openFilterSearchModal');
                const filterSearchModal = document.getElementById('filterSearchModal');
                const closeFilterSearchModalBtn = filterSearchModal ? filterSearchModal.querySelector('.close-filter-btn') : null;

                if (!openFilterSearchModalBtn || !filterSearchModal) {
                    console.error("Filter Search modal or button not found!");
                    console.groupEnd();
                    return;
                }

                openFilterSearchModalBtn.addEventListener('click', function(e) {
                    e.preventDefault();
                    console.log("Opening Filter Search modal...");
                    filterSearchModal.style.display = 'block';
                    filterSearchModal.querySelector('.filter-modal-content').style.animation = 'slideDown 1s forwards';
                });

                if (closeFilterSearchModalBtn) {
                    closeFilterSearchModalBtn.addEventListener('click', function() {
                        console.log("Closing Filter Search modal...");
                        filterSearchModal.querySelector('.filter-modal-content').style.animation = 'slideUpSlow 1s forwards';
                        setTimeout(function() {
                            filterSearchModal.style.display = 'none';
                        }, 1000);
                    });
                }

                console.groupEnd();
            })();

            console.groupEnd(); // Fecha o grupo de debugging geral
        });

        /* ======================================== 
        Sign in script
        ======================================== */
        document.getElementById('loginForm').addEventListener('submit', async function(event) {
            event.preventDefault();

            const form = event.target;
            const formData = new FormData(form);
            const errorMessageDiv = document.getElementById('errorMessage');

            try {
                const response = await fetch(form.action, {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-CSRFToken': formData.get('csrfmiddlewaretoken'),
                    }
                });

                const data = await response.json();

                if (data.success) {
                    window.location.href = data.redirect_url;
                } else {
                    errorMessageDiv.textContent = data.message;
                    errorMessageDiv.style.display = 'block';
                    setTimeout(() => {
                        errorMessageDiv.style.display = 'none';
                    }, 5000);
                }
            } catch (error) {
                console.error('Error:', error);
            }
        });

        /* ======================================== 
        Sign up modal
        ======================================== */
        document.getElementById('signUpForm').addEventListener('submit', async function(event) {
            event.preventDefault(); // Impede o envio do formulário tradicional

            const form = event.target;
            const formData = new FormData(form);
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

            try {
                const response = await fetch(form.action, {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-CSRFToken': csrfToken
                    }
                });

                const result = await response.json();
                const messagesDiv = document.getElementById('signUpMessages');
                
                if (response.ok) {
                    messagesDiv.innerHTML = `<div class="success-message">${result.message}</div>`;
                } else {
                    console.log(result.errors); // Inspecionar os erros no console
                    let errorsHtml = '<div class="error-message">';
                    for (const [field, errorObjects] of Object.entries(result.errors)) {
                        if (Array.isArray(errorObjects)) {
                            errorsHtml += `<p>${field}: ${errorObjects.map(errorObj => errorObj.message).join(', ')}</p>`;
                        } else {
                            errorsHtml += `<p>${field}: ${errorObjects[0].message}</p>`;
                        }
                    }
                    errorsHtml += '</div>';
                    messagesDiv.innerHTML = errorsHtml;
                }

                // Remove a mensagem após 5 segundos
                setTimeout(() => {
                    messagesDiv.innerHTML = '';
                }, 5000);

            } catch (error) {
                console.error('Erro:', error);
                const messagesDiv = document.getElementById('signUpMessages');
                messagesDiv.innerHTML = '<div class="error-message">Erro ao enviar a solicitação. Por favor, tente novamente.</div>';
                // Remove a mensagem após 5 segundos
                setTimeout(() => {
                    messagesDiv.innerHTML = '';
                }, 5000);
            }
        });


        /* ======================================== 
        Slider auto scroll
        ======================================== */
        document.addEventListener('DOMContentLoaded', function() {
            // Seleciona todos os sliders com a classe .auto-scroll
            const sliders = document.querySelectorAll('.auto-scroll');

            sliders.forEach(slider => {
                let isDown = false;
                let startX;
                let scrollLeft;
                let raf;
                let isAutoScrolling = false;
                let autoScrollStartTime;
                let moveTimeout;

                // Configurações personalizáveis
                const SCROLL_DURATION = 15000; // duração do auto-scroll (15s)
                const SCROLL_SPEED = 10;       // pixels por tick (mais lento)
                const TICK_INTERVAL = 50;      
                const RESET_TRANSITION = 500;  

                // Função para iniciar o auto-scroll suave
                function startAutoScroll() {
                    if (isAutoScrolling) return;
                    isAutoScrolling = true;
                    autoScrollStartTime = Date.now();

                    function scrollStep() {
                        if (!isAutoScrolling || Date.now() - autoScrollStartTime > SCROLL_DURATION) {
                            stopAutoScroll();
                            return;
                        }

                        slider.scrollLeft += SCROLL_SPEED / (1000 / TICK_INTERVAL);
                        raf = requestAnimationFrame(scrollStep);

                        // Se chegou no final, agenda reset suave
                        if (slider.scrollLeft >= slider.scrollWidth - slider.clientWidth) {
                            setTimeout(() => {
                                slider.style.transition = `scroll-left ${RESET_TRANSITION}ms ease`;
                                slider.scrollLeft = 0;
                                setTimeout(() => {
                                    slider.style.transition = ''; // Remove transição após completar
                                }, RESET_TRANSITION);
                            }, 100);
                        }
                    }

                    raf = requestAnimationFrame(scrollStep);
                }

                function stopAutoScroll() {
                    isAutoScrolling = false;
                    if (raf) {
                        cancelAnimationFrame(raf);
                        raf = null;
                    }
                }

                // Cada slider começa com delay aleatório pra não ficar sincronizado
                setTimeout(() => {
                    setInterval(() => {
                        if (!isDown && !isAutoScrolling) startAutoScroll();
                    }, 20000 + Math.random() * 5000); // 20-25s entre ciclos
                }, Math.random() * 5000); // atraso inicial aleatório

                // Eventos para drag com mouse
                slider.addEventListener('mousedown', (e) => {
                    isDown = true;
                    slider.classList.add('active');
                    startX = e.pageX - slider.offsetLeft;
                    scrollLeft = slider.scrollLeft;
                    stopAutoScroll();
                    e.preventDefault();
                }, true);

                slider.addEventListener('mouseleave', () => {
                    isDown = false;
                    slider.classList.remove('active');
                }, true);

                slider.addEventListener('mouseup', (e) => {
                    isDown = false;
                    slider.classList.remove('active');
                    e.preventDefault();
                }, true);

                slider.addEventListener('mousemove', (e) => {
                    if (!isDown) return;
                    if (moveTimeout) clearTimeout(moveTimeout);
                    moveTimeout = setTimeout(() => {
                        e.preventDefault();
                        const x = e.pageX - slider.offsetLeft;
                        const walk = (x - startX) * 2; // Sensibilidade
                        slider.scrollLeft = scrollLeft - walk;
                    }, 10);
                }, true);

                // Eventos para drag com touch
                slider.addEventListener('touchstart', (e) => {
                    isDown = true;
                    startX = e.touches[0].pageX - slider.offsetLeft;
                    scrollLeft = slider.scrollLeft;
                    stopAutoScroll();
                    e.preventDefault();
                }, true);

                slider.addEventListener('touchend', (e) => {
                    isDown = false;
                    e.preventDefault();
                }, true);

                slider.addEventListener('touchmove', (e) => {
                    if (!isDown) return;
                    e.preventDefault();
                    const x = e.touches[0].pageX - slider.offsetLeft;
                    const walk = (x - startX) * 2;
                    slider.scrollLeft = scrollLeft - walk;
                }, true);

                // Suporte a teclado (setas esquerda/direita)
                slider.addEventListener('keydown', (e) => {
                    if (e.key === 'ArrowLeft') {
                        slider.scrollLeft -= 100;
                        stopAutoScroll();
                    } else if (e.key === 'ArrowRight') {
                        slider.scrollLeft += 100;
                        stopAutoScroll();
                    }
                });

                // Torna o slider focável para teclado
                slider.setAttribute('tabindex', '0');

                // Cleanup no unload da página
                window.addEventListener('beforeunload', () => {
                    stopAutoScroll();
                });
            });

            
        });

    document.addEventListener('DOMContentLoaded', function() {
            const sliders = document.querySelectorAll('.auto-scroll');
            console.log('Sliders encontrados:', sliders.length, sliders);
            // Resto do código...
            });

        


        /* **************************************************************************************************************** 
        ADD NEW AD PAGE 
        ******************************************************************************************************************* */
        

        /* ======================================== 
        Image preview
        ======================================== */
        function removeImage(previewId, inputId) {
            const preview = document.getElementById(previewId);
            const input = document.getElementById(inputId);
            const removeButton = document.getElementById(`remove-${inputId.split('-')[1]}`);

            // Limpa o valor do input e oculta a imagem de prévia
            input.value = '';
            preview.style.display = 'none';
            removeButton.style.display = 'none'; // Esconde o botão "X"
        }


        function previewImage(event, previewId, removeId) {
            const file = event.target.files[0];
            const preview = document.getElementById(previewId);
            const removeButton = document.getElementById(removeId);

            if (file) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    preview.src = e.target.result; // Define o src da imagem de prévia
                    preview.style.display = 'block'; // Mostra a imagem
                    removeButton.style.display = 'block'; // Mostra o botão "X"
                }
                reader.readAsDataURL(file);
            }
        }


        /* ======================================== 
        Get zipcode add new ad page 
        ======================================== */
        function formatZipCode() {
            const zipcodeInput = document.getElementById('zipcode');
            zipcodeInput.value = zipcodeInput.value.replace(/\D/g, '').trim();
        }

        async function lookupZipCode() {
            const zipcode = document.getElementById('zipcode').value;

            if (zipcode === '') {
                alert('Please enter a ZIP code.');
                return;
            }

            const apiKey = 'd7c365a0-3250-11ef-a238-bb9e4261f4c8';
            const url = `https://app.zipcodebase.com/api/v1/search?apikey=${apiKey}&country=us&codes=${zipcode}`;

            try {
                const response = await fetch(url);
                if (!response.ok) {
                    throw new Error('Network response was not ok');
                }

                const data = await response.json();
                console.log(data);  // Exibe a estrutura completa da resposta para depuração

                if (data.results && data.results[zipcode] && data.results[zipcode][0]) {
                    const result = data.results[zipcode][0];
                    document.getElementById('city').value = result.city;
                    document.getElementById('state').value = result.state;
                } else {
                    alert('ZIP code data not found. Please try a different ZIP code.');
                }
            } catch (error) {
                console.error('There has been a problem with your fetch operation:', error);
                alert('Failed to fetch data. ZIP code might be incorrect, or the API could be down. Please check and try again.');
            }
        }


        

        









      






       