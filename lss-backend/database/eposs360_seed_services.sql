-- WEB DESIGN

INSERT INTO catalog_items (category_id, key, name, description, item_type)
VALUES (1, 'website_basic', 'Website Basis', 'Konzeption und Umsetzung einer kompakten Unternehmenswebsite.', 'service');

INSERT INTO catalog_prices (catalog_item_id, price_net)
VALUES (currval('catalog_items_id_seq'), 1800);

INSERT INTO catalog_keywords (catalog_item_id, keyword)
VALUES 
(currval('catalog_items_id_seq'), 'website'),
(currval('catalog_items_id_seq'), 'homepage'),
(currval('catalog_items_id_seq'), 'webseite');



-- BUSINESS WEBSITE

INSERT INTO catalog_items (category_id, key, name, description, item_type)
VALUES (1, 'website_business', 'Website Business', 'Strategische Website mit Struktur, Conversion-Fokus und CMS.', 'service');

INSERT INTO catalog_prices (catalog_item_id, price_net)
VALUES (currval('catalog_items_id_seq'), 3200);

INSERT INTO catalog_keywords (catalog_item_id, keyword)
VALUES 
(currval('catalog_items_id_seq'), 'website'),
(currval('catalog_items_id_seq'), 'cms'),
(currval('catalog_items_id_seq'), 'business website');



-- SEO SETUP

INSERT INTO catalog_items (category_id, key, name, description, item_type)
VALUES (2, 'seo_setup', 'SEO Grundoptimierung', 'Technische und inhaltliche SEO-Basisoptimierung.', 'service');

INSERT INTO catalog_prices (catalog_item_id, price_net)
VALUES (currval('catalog_items_id_seq'), 900);

INSERT INTO catalog_keywords (catalog_item_id, keyword)
VALUES 
(currval('catalog_items_id_seq'), 'seo'),
(currval('catalog_items_id_seq'), 'google ranking'),
(currval('catalog_items_id_seq'), 'suchmaschinenoptimierung');



-- LANDINGPAGE

INSERT INTO catalog_items (category_id, key, name, description, item_type)
VALUES (1, 'landingpage', 'Landingpage', 'Conversionoptimierte Landingpage für Kampagnen.', 'service');

INSERT INTO catalog_prices (catalog_item_id, price_net)
VALUES (currval('catalog_items_id_seq'), 1200);

INSERT INTO catalog_keywords (catalog_item_id, keyword)
VALUES 
(currval('catalog_items_id_seq'), 'landingpage'),
(currval('catalog_items_id_seq'), 'kampagne'),
(currval('catalog_items_id_seq'), 'conversion');



-- FLYER DESIGN

INSERT INTO catalog_items (category_id, key, name, description, item_type)
VALUES (3, 'flyer_design', 'Flyer Design', 'Konzeption und Gestaltung eines professionellen Flyers.', 'service');

INSERT INTO catalog_prices (catalog_item_id, price_net)
VALUES (currval('catalog_items_id_seq'), 450);

INSERT INTO catalog_keywords (catalog_item_id, keyword)
VALUES 
(currval('catalog_items_id_seq'), 'flyer'),
(currval('catalog_items_id_seq'), 'print'),
(currval('catalog_items_id_seq'), 'flyer design');



-- CORPORATE DESIGN

INSERT INTO catalog_items (category_id, key, name, description, item_type)
VALUES (7, 'corporate_design', 'Corporate Design', 'Gestaltung eines konsistenten visuellen Markenauftritts.', 'service');

INSERT INTO catalog_prices (catalog_item_id, price_net)
VALUES (currval('catalog_items_id_seq'), 1500);

INSERT INTO catalog_keywords (catalog_item_id, keyword)
VALUES 
(currval('catalog_items_id_seq'), 'corporate design'),
(currval('catalog_items_id_seq'), 'branding'),
(currval('catalog_items_id_seq'), 'marke');



-- SOCIAL MEDIA SETUP

INSERT INTO catalog_items (category_id, key, name, description, item_type)
VALUES (6, 'social_setup', 'Social Media Setup', 'Einrichtung professioneller Social Media Profile.', 'service');

INSERT INTO catalog_prices (catalog_item_id, price_net)
VALUES (currval('catalog_items_id_seq'), 600);

INSERT INTO catalog_keywords (catalog_item_id, keyword)
VALUES 
(currval('catalog_items_id_seq'), 'social media'),
(currval('catalog_items_id_seq'), 'instagram'),
(currval('catalog_items_id_seq'), 'facebook');



-- CONTENT PACKAGE

INSERT INTO catalog_items (category_id, key, name, description, item_type)
VALUES (5, 'content_package', 'Contentpaket Website', 'Texterstellung und Contentstruktur für Websiteprojekte.', 'service');

INSERT INTO catalog_prices (catalog_item_id, price_net)
VALUES (currval('catalog_items_id_seq'), 800);

INSERT INTO catalog_keywords (catalog_item_id, keyword)
VALUES 
(currval('catalog_items_id_seq'), 'content'),
(currval('catalog_items_id_seq'), 'texte'),
(currval('catalog_items_id_seq'), 'webtexte');
