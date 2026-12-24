"""Keep public profile content product-facing and referenced artwork self-contained."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parent.parent
profile = (root / 'profile/README.md').read_text()
allowed_links = {
    'https://theinferenceai.tech',
    'https://theinferenceai.tech/learn',
    'https://theinferenceai.tech/problems',
    'https://theinferenceai.tech/blog',
    'https://theinferenceai.tech/interview-articles',
    'https://theinferenceai.tech/academy',
    'https://theinferenceai.tech/compiler',
    'https://theinferenceai.tech/research',
    'https://theinferenceai.tech/learn/inference-handbook',
    'https://github.com/harshalDharpure',
    'https://github.com/TheInferenceAI-tech/ai-engineering-roadmap',
    'https://github.com/TheInferenceAI-tech/agentic-ai-fieldguide',
    'https://github.com/TheInferenceAI-tech/python-for-ai-engineers',
    'https://github.com/TheInferenceAI-tech/machine-learning-labs',
    'https://github.com/TheInferenceAI-tech/llm-engineering-labs',
    'https://github.com/TheInferenceAI-tech/inference-engineering-labs',
    'https://github.com/TheInferenceAI-tech/ai-engineering-interviews',
}
for link in re.findall(r'https?://[^\s)"<>]+', profile):
    assert link in allowed_links, 'Public profile link requires explicit review'
assert '<img ' in profile and 'alt="InferenceAI' in profile, 'Descriptive image required'
for term in ['platform-web', 'admin-console', 'DEPLOY_HOST', 'SMTP_PASS', 'OWNER_TOTP_SECRET', 'postgresql://']:
    assert term not in profile, 'Internal implementation does not belong in the public profile'
for name in ['profile-light.svg', 'profile-dark.svg']:
    assert '../assets/' + name in profile
    tree = ET.parse(root / 'assets' / name)
    svg = tree.getroot()
    assert svg.attrib.get('viewBox') == '0 0 1280 320'
    for element in svg.iter():
        assert element.tag.rsplit('}', 1)[-1] not in ['script', 'foreignObject', 'image', 'animate', 'animateTransform']
        for attribute, value in element.attrib.items():
            assert not attribute.lower().startswith('on'), 'No event handlers'
            assert not re.search(r'https?://|javascript:|data:', value, re.I), 'No remote/embedded resources'
    assert svg.find('{http://www.w3.org/2000/svg}title') is not None
print('Public profile links, boundary and self-contained SVG checks passed')
