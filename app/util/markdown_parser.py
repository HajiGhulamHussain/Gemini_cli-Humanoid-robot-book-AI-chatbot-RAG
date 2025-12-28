import os
import re
import yaml
from typing import Dict, List, Optional

class DocusaurusMarkdownParser:
    def __init__(self, docs_base_path: str = "website/docs", i18n_base_path: str = "website/i18n"):
        self.docs_base_path = docs_base_path
        self.i18n_base_path = i18n_base_path

    def _extract_front_matter_and_content(self, markdown_content: str) -> (Dict, str):
        """
        Extracts YAML front matter and the main content from a markdown string.
        Assumes front matter is at the very beginning, enclosed by '---'.
        """
        front_matter = {}
        content = markdown_content
        match = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)', markdown_content, re.DOTALL)
        if match:
            try:
                front_matter = yaml.safe_load(match.group(1)) or {}
                content = match.group(2).strip()
            except yaml.YAMLError:
                # If YAML is malformed, treat entire content as just content
                pass
        return front_matter, content

    def _clean_markdown_text(self, text: str) -> str:
        """
        Cleans markdown text by removing common Docusaurus-specific syntax,
        HTML tags, and consolidating whitespace.
        """
        # Remove Docusaurus <Tabs> and similar JSX-like components
        text = re.sub(r'<[A-Z][a-zA-Z0-9]*(\s[^>]*)?>.*?<\/[A-Z][a-zA-Z0-9]*>', '', text, flags=re.DOTALL)
        text = re.sub(r'<[A-Z][a-zA-Z0-9]*(\s[^>]*)?/>', '', text) # Self-closing tags

        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)

        # Remove markdown specific syntax (headings, bold, italics, links, images)
        text = re.sub(r'#{1,6}\s.*', '', text) # Headings already extracted, remove for content clean up
        text = re.sub(r'\[(.*?)\]\(.*\)', r'\1', text) # Links - keep text, remove URL
        text = re.sub(r'!\\\[(.*?)\]\(.*\)', r'\1', text) # Images - keep alt text
        text = re.sub(r'(\*\*|__)(.*?)(\*\*|__)', r'\2', text) # Bold
        text = re.sub(r'(\*|_)(.*?)(\*|_)', r'\2', text) # Italics
        text = re.sub(r'`(.*?)`', r'\1', text) # Inline code
        text = re.sub(r'```.*?```', '', text, flags=re.DOTALL) # Code blocks

        # Remove multiple newlines and extra spaces
        text = re.sub(r'\n\s*\n', '\n\n', text)
        text = re.sub(r'[ \t]+', ' ', text)
        text = text.strip()
        return text

    def _extract_headings(self, content: str) -> List[Dict]:
        """
        Extracts headings and their levels from markdown content.
        Returns a list of dictionaries with 'level', 'text', 'start_index', 'end_index'.
        """
        headings = []
        # Find all headings (H1 to H6)
        matches = re.finditer(r'^(#+)\s*(.*)', content, re.MULTILINE)
        for match in matches:
            level = len(match.group(1))
            text = match.group(2).strip()
            headings.append({
                'level': level,
                'text': text,
                'start_index': match.start(),
                'end_index': match.end()
            })
        return headings

    def load_markdown_file(self, file_path: str, locale: str = 'en') -> Optional[Dict]:
        """
        Loads and parses a single Docusaurus markdown file.
        Returns a dictionary containing content, metadata, and headings.
        """
        full_path = self._get_full_path(file_path, locale)
        if not os.path.exists(full_path):
            print(f"File not found: {full_path}")
            return None

        with open(full_path, 'r', encoding='utf-8') as f:
            markdown_content = f.read()

        front_matter, raw_content = self._extract_front_matter_and_content(markdown_content)
        headings = self._extract_headings(raw_content)
        cleaned_content = self._clean_markdown_text(raw_content)

        # Determine chapter_title and section_title.
        # For Docusaurus, the first H1 in _category_.json is often the chapter title
        # or it could be derived from the front matter 'title' or the first H1 in the doc.
        chapter_title = front_matter.get('title') or (headings[0]['text'] if headings else 'Unknown Chapter')
        # For simplicity, we can set section_title to be the first H2 or similar within the chunk later

        return {
            'file_path': file_path,
            'locale': locale,
            'front_matter': front_matter,
            'raw_content': raw_content,
            'cleaned_content': cleaned_content,
            'headings': headings,
            'chapter_title': chapter_title,
            # 'section_title' will be determined during chunking for each specific chunk
        }

    def _get_full_path(self, relative_path: str, locale: str) -> str:
        """
        Constructs the full path to a Docusaurus markdown file,
        considering both default (en) and i18n locales.
        """
        if locale == 'en':
            return os.path.join(self.docs_base_path, relative_path)
        else:
            # i18n paths are typically like: website/i18n/ur/docusaurus-plugin-content-docs/current/path/to/doc.md
            # The relative_path here is expected to be like '01-physical-ai-intro/ch01-what-is-physical-ai.md'
            # We need to prepend 'docusaurus-plugin-content-docs/current/'
            i18n_doc_path_segment = os.path.join('docusaurus-plugin-content-docs', 'current', relative_path)
            return os.path.join(self.i18n_base_path, locale, i18n_doc_path_segment)

    def load_all_markdown_docs(self) -> List[Dict]:
        """
        Loads and parses all relevant markdown documentation files for all configured locales.
        This will include English and Roman Urdu content for Chapters 1-4.
        """
        all_docs_data = []
        doc_paths_to_process = [
            '01-physical-ai-intro/index.md',
            '01-physical-ai-intro/ch01-what-is-physical-ai.md',
            '01-physical-ai-intro/ch02-embodied-intelligence.md',
            '01-physical-ai-intro/ch03-humanoids-overview.md',
            'ros2-middleware.md',
            'isaac-sim-synthetic-data.md',
            'vision-language-action.md',
            # Add other chapter files as needed, ensuring they correspond to Chapters 1-4
        ]

        locales_to_process = ['en', 'ur'] # Configured locales

        for locale in locales_to_process:
            for doc_path in doc_paths_to_process:
                doc_data = self.load_markdown_file(doc_path, locale)
                if doc_data:
                    all_docs_data.append(doc_data)
        return all_docs_data

# Example Usage (for testing during development)
if __name__ == "__main__":
    parser = DocusaurusMarkdownParser()
    all_docs = parser.load_all_markdown_docs()

    if all_docs:
        print(f"Loaded {len(all_docs)} documents.")
        # You can inspect the loaded data here
        for doc in all_docs:
            print(f"--- Doc: {doc['file_path']} ({doc['locale']}) ---")
            print(f"Chapter Title: {doc['chapter_title']}")
            print(f"Headings: {doc['headings']}")
            print(f"Cleaned Content Snippet: {doc['cleaned_content'][:200]}...")
            print("\n" * 2)
    else:
        print("No documents loaded.")
