import re
import os

def merge_markdown():
    readme_path = 'docs/README.md'
    output_path = 'dispatcher-user-manual-complete.md'
    
    with open(readme_path, 'r', encoding='utf-8') as f:
        readme_content = f.read()

    # Extract links: [Title](Path)
    # This regex captures the title and the path
    links = re.findall(r'-\s+\[(.*?)\]\((.*?)\)', readme_content)
    
    seen_paths = set()
    merged_content = ["# IP广播对讲融合调度软件用户手册\n\n"]
    
    # Add a TOC to the merged file
    merged_content.append("[TOC]\n\n")

    base_dir = 'docs'

    for title, relative_path in links:
        # Resolve full path
        full_path = os.path.join(base_dir, relative_path)
        
        # Normalize path to handle duplicates correctly
        norm_path = os.path.normpath(full_path)
        
        if norm_path in seen_paths:
            continue
        seen_paths.add(norm_path)
        
        if not os.path.exists(norm_path):
            print(f"Warning: File not found: {norm_path}")
            continue
            
        with open(norm_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Fix image paths
        # Replace ../images/ or ../../images/ with images/
        content = re.sub(r'\(\.\./+images/', '(images/', content)
        # Also handle potential existing ./images/ if any (though unlikely given structure)
        
        # Add a page break for PDF generation (standard markdown extension often used)
        merged_content.append(f"\n<div style='page-break-after: always;'></div>\n\n")
        
        # Append content
        # Ensure there is a newline before and after
        merged_content.append(content)
        merged_content.append("\n")

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("".join(merged_content))
    
    print(f"Successfully created {output_path}")

if __name__ == "__main__":
    merge_markdown()
