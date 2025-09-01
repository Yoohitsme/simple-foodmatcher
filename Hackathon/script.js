document.getElementById('ingredientForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  const ingredients = document.getElementById('ingredients').value;
  const res = await fetch('/get_recipes', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ ingredients })
  });
  const data = await res.json();
  const container = document.getElementById('recipeCards');
  container.innerHTML = '';
  data.recipes.forEach((recipe, i) => {
    const card = document.createElement('div');
    card.className = 'card';
    card.innerHTML = `<strong>Recipe ${i + 1}</strong><br>${recipe}`;
    card.onclick = () => {
      const phone = prompt("Enter your phone number to receive this recipe via SMS:");
      if (phone) {
        fetch('/send_sms', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ phone, recipe })
        });
        alert("Recipe sent!");
      }
    };
    container.appendChild(card);
  });
});