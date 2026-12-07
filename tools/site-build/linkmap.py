"""Point every href="#" whose visible label names a page to that page. Idempotent."""
import re
MAP = [
 ('Publishers','publishers.html'), ('User Acquisition','user-acquisition.html'), ('Branding','branding.html'),
 ('Self-serve DSP','self-serve-dsp.html'), ('Self-serving DSP','self-serve-dsp.html'), ('Gaming','gaming.html'),
 ('Contextual Targeting','contextual-targeting.html'), ('Machine Learning','machine-learning.html'),
 ('Creative Technology','creative-technology.html'), ('About Us','about.html'), ('Our Approach','our-approach.html'),
 ('Careers','careers.html'), ('Contact Us','contact.html'), ('Investors','investors.html'), ('Offers','offers.html'),
 ('Studio','studio.html'), ('Blogs','blog.html'), ('Blog','blog.html'), ('Glossary','glossary.html'),
 ('Case Studies','case-studies.html'), ('Privacy Policy','privacy.html'), ('Terms of Service','terms.html'),
 ('View All Case Study','case-studies.html'), ('Next story','case-studies.html'), ('← Previous story','case-studies.html'),
]
A = re.compile(r'<a\b([^>]*?)href="#"([^>]*)>(.*?)</a>', re.S)
def label(inner):
    t = re.sub(r'<[^>]+>', ' ', inner); return re.sub(r'\s+', ' ', t).strip()
def wire(h, current=None):
    def sub(m):
        lab = label(m.group(3))
        for k, f in MAP:
            if lab == k or lab.startswith(k + ' ') or lab.startswith(k):
                if lab.startswith(k) and len(lab) > len(k) and lab[len(k)].isalpha() and k not in ('Publishers',): continue
                extra = ' aria-current="page"' if f == current and 'aria-current' not in m.group(0) else ''
                return f'<a{m.group(1)}href="{f}"{extra}{m.group(2)}>{m.group(3)}</a>'
        return m.group(0)
    h = A.sub(sub, h)
    # header "Case Studies" item and mega-menu result links used index.html#cases: send them to the listing
    h = h.replace('class="ni" href="index.html#cases">Case Studies</a>', 'class="ni" href="case-studies.html">Case Studies</a>')
    h = h.replace('<a href="index.html#cases">Case Studies →</a>', '<a href="case-studies.html">Case Studies →</a>')
    return h
if __name__ == '__main__':
    import sys
    for p in sys.argv[1:]:
        s = open(p).read(); n = wire(s); open(p, 'w').write(n)
        print(p, 'remaining href="#":', len(re.findall(r'href="#"', n)))
