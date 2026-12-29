# Ayurvedic Herbs Open Reference Dataset (India)

A curated, machine-readable open dataset of commonly used raw Ayurvedic herbs, herbal powders, and botanical names—maintained by **Pansari Pro** (`pansaripro.com`), Muzaffarnagar, Uttar Pradesh, India.

This repository is intended for researchers, developers, students, and wellness writers looking for clean, structured botanical references (English/Hindi names, Latin binomials, plant parts used, traditional Ayurvedic context, and handling/storage guidelines) in **JSON** format.

> **Disclaimer:** This dataset is for educational and informational reference only. It does not constitute medical advice and does not claim to diagnose, treat, cure, or prevent any disease. Always consult a qualified healthcare practitioner before consuming herbs or dietary supplements.

---

## Quick Reference Table

| Common Name | Hindi Name | Botanical Name | Part Used | Typical Forms | Reference Guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Ashwagandha | अश्वगंधा | *Withania somnifera* | Root | Whole dried root, fine powder | [Ashwagandha Guide](https://pansaripro.com/product/pure-ashwagandha-powder/) |
| Choti Harad | छोटी हरड़ | *Terminalia chebula* | Fruit (immature/small) | Whole dried fruit, powder | [Choti Harad Guide](https://pansaripro.com/shop) |
| Shatavari | शतावरी | *Asparagus racemosus* | Root | Dried root, fine powder | [Shatavari Guide](https://pansaripro.com/shop) |
| Triphala (3-fruit blend) | त्रिफला | *Emblica officinalis*, *Terminalia bellirica*, *Terminalia chebula* | Dried fruits | Powder | [Triphala Guide](https://pansaripro.com/shop) |

---

## Dataset Files

* `data/herbs.json` — Structured JSON array containing botanical metadata, traditional Ayurvedic properties (*Rasa*, *Guna*, *Virya*, *Vipaka*), common commercial forms, and storage recommendations.
* `GLOSSARY.md` — Clear, neutral explanations of common sourcing, drying, and grading terms (e.g., raw root vs. extract, shade drying vs. heat-pump dehydration).
* `LICENSE` — CC-BY-4.0 / open reference attribution license.

## Usage Example (JavaScript / Node.js)

```js
const response = await fetch(
  "https://raw.githubusercontent.com/pansaripro/ayurvedic-herbs-open-dataset/main/data/herbs.json"
);
const herbs = await response.json();
console.log(herbs.find((h) => h.id === "ashwagandha"));
```

## Contributing & Attribution

If you use this dataset in a blog, app, or research project, attribution with a link to `https://pansaripro.com` is appreciated. To suggest a botanical correction or additional herb entry, please open an Issue or Pull Request.

* **Maintainer:** Pansari Pro (Pansari Organic Store)
* **Location:** Rohana Khurd, Muzaffarnagar, Uttar Pradesh, India
* **Website:** [https://pansaripro.com](https://pansaripro.com)
* **Support:** support@pansaripro.com
