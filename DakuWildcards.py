"""DakuStudios Wildcards Node - Load and randomize wildcards from organized categories.

This node allows you to browse wildcard categories and randomly select wildcards
for use in your ComfyUI prompts.
"""

import os
import random
from pathlib import Path

# Path to the organized wildcards directory
WILDCARDS_BASE = Path(__file__).parent / "wildcards"

class DakuWildcardLoader:
    """Load a random wildcard from a specified category."""
    
    @classmethod
    def INPUT_TYPES(cls):
        # Get all category directories
        categories = [d.name for d in WILDCARDS_BASE.iterdir() if d.is_dir()]
        return {
            "required": {
                "category": (categories, {"default": "anatomy"}),
                "random_seed": ("INT", {"default": 0, "min": 0, "max": 999999999}),
            },
            "optional": {
                "file_pattern": ("STRING", {"default": "*.txt", "placeholder": "*.txt"}),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    FUNCTION = "load_wildcard"
    CATEGORY = "DakuStudios/Wildcards"
    
    def load_wildcard(self, category, random_seed=0, file_pattern="*.txt"):
        cat_dir = WILDCARDS_BASE / category
        if not cat_dir.exists():
            return ("Error: Category not found",)
        
        files = list(cat_dir.glob(file_pattern))
        if not files:
            return (f"No wildcards found in {category}",)
        
        # Use seed for reproducibility
        random.seed(random_seed)
        selected = random.choice(files)
        
        try:
            content = selected.read_text(encoding="utf-8")
            return (content.strip(),)
        except Exception as e:
            return (f"Error reading file: {str(e)}",)

class DakuWildcardCategoryBrowser:
    """Browse all wildcard categories and their file counts."""
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "search_term": ("STRING", {"default": "", "placeholder": "Search term (optional)"}),
            }
        }
    
    RETURN_TYPES = ("STRING",)
    FUNCTION = "browse_categories"
    CATEGORY = "DakuStudios/Wildcards"
    
    def browse_categories(self, search_term=""):
        info = []
        info.append("=== DakuStudios Wildcard Categories ===\n\n")
        
        for cat in sorted(WILDCARDS_BASE.iterdir()):
            if not cat.is_dir():
                continue
            files = list(cat.glob("*.txt"))
            count = len(files)
            if search_term and search_term.lower() not in cat.name.lower():
                continue
            info.append(f"{cat.name}: {count} wildcards")
        
        return ("\n".join(info),)

NODE_CLASS_MAPPINGS = {
    "DakuWildcardLoader": DakuWildcardLoader,
    "DakuWildcardCategoryBrowser": DakuWildcardCategoryBrowser,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "DakuWildcardLoader": "🎲 Wildcard Loader",
    "DakuWildcardCategoryBrowser": "📁 Wildcard Category Browser",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]