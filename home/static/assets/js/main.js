        // Inicialize o swiper com autoplay
         var swiper = new Swiper(".mySwiper", {
          slidesPerView: "auto",
          spaceBetween: 13,
          pagination: {
            el: ".swiper-pagination",
            clickable: true,
          },
          // Configuração do autoplay
          autoplay: {
            delay: 4000, // Tempo em milissegundos (4 segundos)
            disableOnInteraction: false, // Permite que o autoplay continue mesmo se o usuário interagir com o swiper
          },
        });

        // Inicialize o novo swiper de categorias
        var categorySwiper;
        function initializeSwiper() {
            var slidesPerView = window.innerWidth > 750 ? 8 : 4;

            if (categorySwiper) {
                categorySwiper.destroy(true, true); // Destrua o Swiper anterior antes de criar um novo
            }

            categorySwiper = new Swiper(".myCategorySwiper", {
                slidesPerView: slidesPerView,
                spaceBetween: 2,
                pagination: {
                    el: ".swiper-pagination",
                    clickable: true,
                },
                autoplay: {
                    delay: 3000, // Tempo em milissegundos (3 segundos) para o novo slider
                    disableOnInteraction: false,
                },
            });
        }

        window.addEventListener('load', initializeSwiper);
        window.addEventListener('resize', initializeSwiper);





        // ========== Slider pure js ========== //
        // Teve um erro ao abrir o menu em outras paginas fique atento a essa função 
        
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







       

        // Back to top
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


        // Show menu 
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



        /* =====================
        Modals 
        ===================== */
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

        /* =====================
        Modals end
        ===================== */


        /* =====================
        Sign in script
        ===================== */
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
        /* =====================
        Sign in end 
        ===================== */


        /* =====================
        Sign up 
        ===================== */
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
        /* =====================
        Sign up end
        ===================== */


       /* ======================================== */
       /* ADD NEW AD PAGE 
       /* ======================================== */
        

       /* ========== Image preview ==========  */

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

        

        /* ====================
        Get zipcode add new ad page 
        ==================== */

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


        /* ==================== 
        Slider automático + arrastar
        ==================== */

        









      






       