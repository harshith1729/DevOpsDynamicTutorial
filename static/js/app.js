document.addEventListener('DOMContentLoaded', function() {
    const gifContainer = document.getElementById('gif-container');

    // Fetch GIFs from our API and display them
    fetch('/api/gifs')
        .then(response => response.json())
        .then(gifs => {
            if (gifs.length === 0) {
                gifContainer.innerHTML = '<p class="text-center col-span-full">No GIFs available right now. Check back later!</p>';
                return;
            }

            gifs.forEach(gif => {
                const card = `
                    <div class="bg-white rounded-lg shadow-md overflow-hidden gif-card">
                        <img src="${gif.url}" alt="${gif.title}" class="w-full h-64 object-cover">
                        <div class="p-6">
                            <h2 class="text-2xl font-bold text-gray-800 mb-2">${gif.title}</h2>
                            <p class="text-gray-700 text-3xl font-semibold mb-4">$${gif.price}</p>
                            <button class="w-full bg-blue-500 hover:bg-blue-600 text-white font-bold py-2 px-4 rounded">
                                Add to Cart
                            </button>
                        </div>
                    </div>
                `;
                gifContainer.innerHTML += card;
            });
        })
        .catch(error => {
            console.error('Error fetching GIFs:', error);
            gifContainer.innerHTML = '<p class="text-center col-span-full text-red-500">Could not load GIFs. Please try again.</p>';
        });
});