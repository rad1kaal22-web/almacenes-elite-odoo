# Almacenes Elite Connector for Odoo

Buy office supplies, stationery and school material from **Almacenes Elite** (Spain) from your Odoo: shop on
almaceneselite.com already signed in (Purchase › Almacenes Elite), with your prices, approvals and payment method, and the
order comes back to Odoo as a confirmed purchase order. An RFQ of your Odoo (for instance, your replenishment) opens on the
website with its products in the cart; RFQs show stock, expected dates, alternatives with stock and how much is missing to
avoid shipping costs. Shipments, tracking numbers and returns follow on the purchase order, and Almacenes Elite invoices are
created as draft vendor bills with the original PDF.

* Branch `18.0`: Odoo 18 (Community and Enterprise, on Odoo.sh or on-premise). Other branches: `17.0`, `19.0`.
* New customers sign up from Odoo; existing customers link their account by tax ID, confirmed by email.
* License: LGPL-3.

## Español

Compra material de oficina, papelería y escolar a **Almacenes Élite** desde tu Odoo: entras en almaceneselite.com ya
identificado (Compra › Almacenes Élite), con tus precios, tus aprobaciones y tu forma de pago, y el pedido vuelve a Odoo como
pedido de compra confirmado. Una solicitud de tu Odoo (por ejemplo, tu reposición) se abre en la cesta de la web; las
solicitudes dicen el stock, la fecha prevista, la alternativa con stock y cuánto falta para no pagar portes. El seguimiento y
las devoluciones van en el pedido de compra, y las facturas llegan como facturas de proveedor en borrador con el PDF original.

Soporte: pedidos@almaceneselite.com · https://almaceneselite.com

## Installation

1. Python dependency: `requests` (`pip install requests`; it is already installed with Odoo).
2. Copy `almacenes_elite_connector` into your addons path, update the apps list and install **Almacenes Elite Connector**
   (it depends on Purchase).
3. Odoo 17.0: the scheduled actions also need *Number of Calls* = -1 (Settings › Technical › Scheduled Actions); that field
   does not exist from 18.0. Better use the `17.0` branch.

## Configuration

1. Purchase › Configuration › Settings › Almacenes Elite (administrator).
2. «Create my account or link the one I have»: a new account, or your existing one linked by tax ID after you confirm it by
   email. Or paste the connection key that Almacenes Elite gave you.
3. Tick «Enable the connection» and press «Connect and check»: Almacenes Elite becomes a vendor, with your delivery addresses
   and the shipping costs product.
4. Optional: bills import and automatic posting, nightly prices, replenishment reminders, product images.

The address of Almacenes Elite must be `https://` (the key is never sent unencrypted). The connection key (`ea_api_key`) is
stored in the database in plain text, like other Odoo API keys of this kind: it is a password field readable only by
administrators (`base.group_system`); give that group only to people you trust and protect your database backups.

## Permissions

* Settings, key and address: Administration / Settings (`base.group_system`).
* Shopping on the website, RFQs, «How it works», return from the website: Purchase / User (`purchase.group_purchase_user`).
* «Update now»: Purchase / Administrator (`purchase.group_purchase_manager`).

## Scheduled actions

* Every hour: order status, shipments, tracking numbers and invoices.
* Every 10 minutes: pending connections, and the orders placed on the website during the 12 hours after opening it from Odoo
  (does nothing otherwise).
* Every night (02:40): prices, stock, expected dates and alternatives of the products you buy; replenishment reminders.

Only one update per company runs at a time; an order or invoice that fails is skipped (and shown as the last error in the
settings) without stopping the others.

## Data sent to Almacenes Elite (GDPR)

Nothing is sent until the connection is enabled. Then: the RFQs you open on the website (references, quantities, your RFQ
number, the cost center of their analytic accounts), the references of the Almacenes Elite products you buy (for prices and
stock), the ids of your delivery addresses already in Odoo and the address of this Odoo (to come back). When signing up: your
company data (name, tax ID, address) and the contact name, email and phone; when asking for another payment method: the name,
email and phone of the user who asks. Nothing else (no other contacts, sales or accounting data). See the privacy policy on
almaceneselite.com.

## Troubleshooting

* «Last synchronisation error» in the settings shows the last problem (also in the server log, `almacenes_elite_connector`).
* «Could not reach Almacenes Elite»: outgoing HTTPS from the Odoo server to almaceneselite.com must be allowed.
* An order placed on the website did not come back: it arrives with the next update (10 minutes or one hour), or press
  Purchase › Almacenes Elite › «Update now».
* Upgrading from 18.0.1.1.0 with duplicate orders or bills: the server log warns that the unique index was not created;
  merge or delete the duplicates and upgrade again.

## Tests

```
odoo-bin -d <db> -i almacenes_elite_connector --test-enable --stop-after-init
```

The tests use a fake Almacenes Elite API (no network).

## Changelog

* 18.0.1.2.0: one failing order or invoice no longer blocks the synchronisation; confirmed orders keep their shipping line
  updated; one update per company at a time and unique orders/bills in the database; signed return address from the website
  and group checks on its routes; https required for the key; product images only from Almacenes Elite (https, 10 MB, real
  images); tracking links only http(s); invoices without number ignored; nightly errors shown in the settings; «How it works»
  for purchase users; «Update now» for purchase administrators only.
