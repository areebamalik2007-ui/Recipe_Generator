import streamlit as st
import os
import random
from PIL import Image
from AIRecipeGenerator import RecipeGenerator

# Absolute path to recipe banner image
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BANNER_PATH = os.path.join(SCRIPT_DIR, "recipe_banner.png")

# Set Streamlit Page Configuration
st.set_page_config(
    page_title="ChefMind AI - Smart Recipe Generator",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Premium Styling (CSS)
st.markdown("""
    <style>
        /* Import Google Fonts */
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Playfair+Display:ital,wght@0,600;0,800;1,400&display=swap');
        
        /* Apply Custom Typography */
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }
        
        h1, h2, h3 {
            font-family: 'Playfair Display', serif;
            font-weight: 800;
        }

        /* Gradient title text */
        .gourmet-title {
            background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 3rem;
            font-weight: 800;
            margin-bottom: 0.5rem;
        }
        
        .gourmet-subtitle {
            color: #6C7A89;
            font-size: 1.1rem;
            margin-bottom: 2rem;
            font-weight: 300;
        }

        /* Sidebar Styling */
        [data-testid="stSidebar"] {
            background-color: #0F172A;
            border-right: 1px solid #1E293B;
        }
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] h4,
        [data-testid="stSidebar"] h5,
        [data-testid="stSidebar"] h6,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] .stMarkdown p {
            color: #F8FAFC !important;
        }

        /* Custom buttons styling */
        .stButton>button {
            background: linear-gradient(135deg, #FF6B6B 0%, #FF8E53 100%) !important;
            color: white !important;
            border: none !important;
            border-radius: 30px !important;
            padding: 0.6rem 2rem !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            transition: all 0.3s ease !important;
            box-shadow: 0 4px 15px rgba(255, 107, 107, 0.4) !important;
        }
        
        .stButton>button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(255, 107, 107, 0.6) !important;
        }

        .stButton>button:active {
            transform: translateY(1px) !important;
        }

        /* Card container for generated recipes */
        .recipe-card {
            background-color: #FFFFFF;
            border-radius: 20px;
            padding: 2.5rem;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
            border: 1px solid #E2E8F0;
            margin-top: 1.5rem;
            margin-bottom: 1.5rem;
            transition: all 0.3s ease;
        }
        
        /* Dark mode support wrapper for cards */
        @media (prefers-color-scheme: dark) {
            .recipe-card {
                background-color: #1E293B;
                border: 1px solid #334155;
                box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
            }
        }

        .history-card {
            background-color: #F8FAFC;
            border-radius: 12px;
            padding: 1rem;
            margin-bottom: 1rem;
            border: 1px solid #E2E8F0;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        
        @media (prefers-color-scheme: dark) {
            .history-card {
                background-color: #0F172A;
                border: 1px solid #1E293B;
            }
        }

        .history-card:hover {
            border-color: #FF8E53;
            transform: translateX(3px);
        }

        /* Accent badges */
        .badge {
            background-color: #F1F5F9;
            color: #475569;
            padding: 0.3rem 0.8rem;
            border-radius: 15px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-right: 0.5rem;
            display: inline-block;
        }
        
        @media (prefers-color-scheme: dark) {
            .badge {
                background-color: #1E293B;
                color: #CBD5E1;
            }
        }
    </style>
""", unsafe_allow_html=True)

# List of popular random ingredient profiles for "Surprise Me"
INGREDIENT_PROSETS = [
    "chicken breast, garlic, olive oil, rosemary, lemon, cherry tomatoes",
    "paneer, bell peppers, onions, heavy cream, ginger, tikka masala spices, cilantro",
    "spaghetti, eggs, pecorino romano cheese, guanciale (or bacon), black pepper",
    "tofu, soy sauce, broccoli, sesame oil, garlic, fresh ginger, spring onions",
    "salmon fillets, asparagus, lemon, butter, dill, garlic powder",
    "avocado, sourdough bread, cherry tomatoes, feta cheese, red pepper flakes, olive oil",
    "quinoa, black beans, sweet potato, avocado, lime, cumin, cilantro, red onion",
    "shrimp, butter, garlic, white wine, parsley, lemon juice, linguine pasta",
    "chickpeas, spinach, coconut milk, curry powder, garlic, onion, crushed tomatoes"
]

# List of popular Cuisines and Diets
CUISINES = ["Any / Global", "Italian", "Indian", "Mexican", "Asian / Chinese", "Japanese", "French", "Thai", "Mediterranean", "Spanish", "American"]
DIETS = ["None / No restriction", "Vegetarian", "Vegan", "Keto", "Gluten-Free", "Paleo", "Low-Carb", "Dairy-Free"]

# Session State Initialization
if "recipe_history" not in st.session_state:
    st.session_state.recipe_history = []

if "current_recipe" not in st.session_state:
    st.session_state.current_recipe = None

if "ingredients_input" not in st.session_state:
    st.session_state.ingredients_input = ""

# Callback for surprise me button
def set_random_ingredients():
    selected_ingredients = random.choice(INGREDIENT_PROSETS)
    st.session_state.ingredients_input = selected_ingredients
    st.session_state.ingredients_textarea = selected_ingredients

# Sidebar Configuration
with st.sidebar:
    if os.path.exists(BANNER_PATH):
        st.image(BANNER_PATH, use_container_width=True)
    else:
        st.warning("Banner image not found.")
    st.markdown("### 🛠️ Culinary Settings")
    
    selected_cuisine = st.selectbox("Cuisine Type", CUISINES)
    selected_diet = st.selectbox("Dietary Restriction", DIETS)
    
    st.markdown("---")
    
    st.markdown("### 📜 Recipe History")
    if not st.session_state.recipe_history:
        st.markdown("<p style='font-style: italic; color: #94A3B8;'>No recipes generated yet.</p>", unsafe_allow_html=True)
    else:
        for idx, item in enumerate(reversed(st.session_state.recipe_history)):
            # Create a clickable item in history
            hist_id = len(st.session_state.recipe_history) - 1 - idx
            hist_title = f"{item['cuisine']} - {item['main_ingredient']}"
            if st.button(hist_title, key=f"hist_btn_{hist_id}", use_container_width=True):
                st.session_state.current_recipe = item
                st.session_state.ingredients_input = item['ingredients']
                st.session_state.ingredients_textarea = item['ingredients']

# Main Application Layout
col1, col2 = st.columns([2, 3])

with col1:
    st.markdown("<div class='gourmet-title'>ChefMind AI</div>", unsafe_allow_html=True)
    st.markdown("<div class='gourmet-subtitle'>Crafting chef-designed recipes using your kitchen ingredients.</div>", unsafe_allow_html=True)
    
    # Check if banner image exists and display it
    if os.path.exists(BANNER_PATH):
        st.image(BANNER_PATH, caption="Fresh & Vibrant Culinary Creativity", use_container_width=True)
    
    st.markdown("### 🍳 Tell us what you have:")
    
    # Ingredients Text Area
    ingredients_text = st.text_area(
        "Ingredients (separated by commas)",
        value=st.session_state.ingredients_input,
        placeholder="e.g. tomatoes, pasta, garlic, olive oil, basil",
        help="Type what you have in your fridge or pantry, separated by commas.",
        height=120,
        key="ingredients_textarea"
    )
    # Update session state with manual edits
    st.session_state.ingredients_input = ingredients_text
    
    col_btn1, col_btn2 = st.columns([1, 1])
    with col_btn1:
        st.button("✨ Surprise Me", on_click=set_random_ingredients, use_container_width=True)
    
    # Clean cuisine/diet descriptions for LLM
    clean_cuisine = selected_cuisine if selected_cuisine != "Any / Global" else "General"
    clean_diet = selected_diet if selected_diet != "None / No restriction" else "None"
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    generate_clicked = st.button("Generate Recipe 🍳", use_container_width=True)

with col2:
    st.markdown("### 🍽️ Your ChefMind  Creation")
    
    # Run recipe generator on click
    if generate_clicked:
        if not st.session_state.ingredients_input.strip():
            st.error("Please enter or generate some ingredients first!")
        else:
            with st.spinner("🧑‍🍳 Head chef is writing your recipe..."):
                try:
                    # Invoke RecipeGenerator from service
                    recipe_content = RecipeGenerator(
                        ingredients=st.session_state.ingredients_input,
                        cuisine=clean_cuisine,
                        diet=clean_diet
                    )
                    
                    # Store current recipe details
                    first_ingredient = st.session_state.ingredients_input.split(',')[0].strip().title()
                    new_recipe = {
                        "ingredients": st.session_state.ingredients_input,
                        "cuisine": clean_cuisine,
                        "diet": clean_diet,
                        "recipe_text": recipe_content,
                        "main_ingredient": first_ingredient if first_ingredient else "Custom"
                    }
                    st.session_state.current_recipe = new_recipe
                    st.session_state.recipe_history.append(new_recipe)
                    st.rerun()
                except Exception as e:
                    st.error(f"Failed to generate recipe: {str(e)}")
                    st.warning("Please check that your GROQ_API_KEY is set correctly in the .env file.")

    # Display Current Recipe
    if st.session_state.current_recipe:
        recipe = st.session_state.current_recipe
        
        # Badges
        st.markdown(f"""
            <div>
                <span class='badge'>Cuisine: {recipe['cuisine']}</span>
                <span class='badge'>Diet: {recipe['diet']}</span>
            </div>
        """, unsafe_allow_html=True)
        
        # Display recipe card
        st.markdown(f"""
            <div class="recipe-card">
                {st.session_state.current_recipe['recipe_text']}
            </div>
        """, unsafe_allow_html=True)
        
        # Export Actions
        col_exp1, col_exp2 = st.columns([1, 1])
        with col_exp1:
            st.download_button(
                label="📥 Download Recipe (.txt)",
                data=recipe['recipe_text'],
                file_name=f"ChefMind_recipe_{recipe['main_ingredient'].lower().replace(' ', '_')}.txt",
                mime="text/plain",
                use_container_width=True
            )
        with col_exp2:
            # Clipboard trick: copy text via code block, or provide easy text field
            st.code(recipe['recipe_text'], language="markdown")
    else:
        st.info("Input your ingredients and click 'Generate Recipe' to see chef instructions here.")
