"""
Branded HTML email templates for Ramp export notifications.
Colors and assets from the Highlands Fellowship brand kit.
"""

# Brand colors
NAVY = "#0d1d41"
TEAL = "#56b6b2"
YELLOW = "#f4b334"
CREAM = "#f2dab2"
LIGHT_GRAY = "#E3E3E3"
MID_GRAY = "#8A8A8A"
NEAR_BLACK = "#1A1A1A"

LOGO_URL = (
    "https://res.cloudinary.com/hfchurch/image/upload"
    "/h_96/Brand%20Guide%20Logos/hf-logo-mark-light.png"
)
WORDMARK_URL = (
    "https://res.cloudinary.com/hfchurch/image/upload"
    "/h_48/Brand%20Guide%20Logos/hf-wordmark-light.png"
)

_BASE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Roboto+Slab:wght@400;500;700&display=swap" rel="stylesheet">
<style>
  body {{ margin:0; padding:0; background:{light_gray}; font-family:'Roboto Slab',Georgia,serif; color:{near_black}; }}
  a {{ color:{teal}; }}
</style>
</head>
<body>
<table width="100%" cellpadding="0" cellspacing="0" role="presentation">

  <!-- Header -->
  <tr><td style="background:{navy}; padding:20px 32px;">
    <table cellpadding="0" cellspacing="0" role="presentation">
      <tr>
        <td style="padding-right:16px; vertical-align:middle;">
          <img src="{logo_url}" height="48" alt="Highlands Fellowship" style="display:block;">
        </td>
        <td style="vertical-align:middle; border-left:1px solid rgba(255,255,255,0.2); padding-left:16px;">
          <img src="{wordmark_url}" height="24" alt="Highlands Fellowship" style="display:block;">
        </td>
      </tr>
    </table>
  </td></tr>

  <!-- Teal accent bar -->
  <tr><td style="background:{teal}; height:4px; font-size:0; line-height:0;">&nbsp;</td></tr>

  <!-- Body card -->
  <tr><td style="padding:24px 16px;">
    <table width="600" align="center" cellpadding="0" cellspacing="0" role="presentation"
           style="background:#ffffff; border-radius:6px; overflow:hidden;
                  box-shadow:0 1px 4px rgba(0,0,0,0.08);">
      <tr><td style="padding:32px 36px;">

        <h2 style="margin:0 0 8px; font-size:20px; font-weight:700; color:{navy};">{heading}</h2>
        <p style="margin:0 0 24px; font-size:15px; line-height:1.6; color:{near_black};">{intro}</p>

        {import_box}

        {skipped_box}

        <p style="margin:24px 0 0; font-size:12px; color:{mid_gray};">Generated: {gen_date}</p>

      </td></tr>
    </table>
  </td></tr>

  <!-- Footer -->
  <tr><td style="padding:0 16px 24px;">
    <table width="600" align="center" cellpadding="0" cellspacing="0" role="presentation">
      <tr><td style="padding:16px 0; text-align:center; border-top:2px solid {teal};">
        <p style="margin:0; font-size:11px; color:{mid_gray}; font-family:'Roboto Slab',Georgia,serif;">
          Highlands Fellowship &bull; Automated Accounting Export
        </p>
      </td></tr>
    </table>
  </td></tr>

</table>
</body>
</html>"""

_IMPORT_BOX = """
<table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin-bottom:20px;">
  <tr>
    <td style="background:{cream}; border-left:4px solid {teal}; border-radius:4px;
               padding:14px 18px;">
      <p style="margin:0 0 6px; font-size:12px; font-weight:700; color:{navy};
                text-transform:uppercase; letter-spacing:0.5px;">Import path in Sage 50</p>
      <p style="margin:0; font-size:14px; color:{near_black}; line-height:1.5;">{import_path}</p>
    </td>
  </tr>
</table>"""

_SKIPPED_BOX = """
<table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin-bottom:20px;">
  <tr>
    <td style="background:#fff8e6; border-left:4px solid {yellow}; border-radius:4px;
               padding:14px 18px;">
      <p style="margin:0 0 8px; font-size:12px; font-weight:700; color:{navy};
                text-transform:uppercase; letter-spacing:0.5px;">
        &#9888;&nbsp; {count} Transaction(s) Skipped &mdash; Action Required
      </p>
      <p style="margin:0 0 10px; font-size:13px; color:{near_black};">
        These were <strong>not included</strong> in the attached file.
        Fix the missing fields in Ramp and they will be picked up on the next export.
      </p>
      {rows}
    </td>
  </tr>
</table>"""

_SKIPPED_BOX_PENDING = """
<table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin-bottom:20px;">
  <tr>
    <td style="background:#fff8e6; border-left:4px solid {yellow}; border-radius:4px;
               padding:14px 18px;">
      <p style="margin:0 0 8px; font-size:12px; font-weight:700; color:{navy};
                text-transform:uppercase; letter-spacing:0.5px;">
        &#9888;&nbsp; {count} Transaction(s) Need Attention &mdash; Export On Hold
      </p>
      <p style="margin:0 0 10px; font-size:13px; color:{near_black};">
        The Payments Journal CSV will <strong>not be sent</strong> until all transactions
        have a Vendor ID. Set the <strong>Accounting Vendor</strong> field in Ramp for
        each item below &mdash; the next daily run will check again and send the CSV when ready.
      </p>
      {rows}
    </td>
  </tr>
</table>"""

_SKIPPED_BOX_NOT_EXPORTED = """
<table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin-bottom:20px;">
  <tr>
    <td style="background:#fff8e6; border-left:4px solid {yellow}; border-radius:4px;
               padding:14px 18px;">
      <p style="margin:0 0 8px; font-size:12px; font-weight:700; color:{navy};
                text-transform:uppercase; letter-spacing:0.5px;">
        &#9888;&nbsp; {count} Transaction(s) Not Yet in Purchases Journal &mdash; Payment CSV On Hold
      </p>
      <p style="margin:0 0 10px; font-size:13px; color:{near_black};">
        The Payments Journal CSV will <strong>not be sent</strong> until all transactions in this
        statement have been exported via the card transaction (Purchases Journal) export. The
        transactions below have not been exported yet &mdash; they may still need to be coded in
        Ramp, or the card transaction task may not have run yet. The next daily run will check
        again automatically.
      </p>
      {rows}
    </td>
  </tr>
</table>"""

_SKIPPED_BOX_PAYMENT_CHANGED = """
<table width="100%" cellpadding="0" cellspacing="0" role="presentation" style="margin-bottom:20px;">
  <tr>
    <td style="background:#fff8e6; border-left:4px solid {yellow}; border-radius:4px;
               padding:14px 18px;">
      <p style="margin:0 0 8px; font-size:12px; font-weight:700; color:{navy};
                text-transform:uppercase; letter-spacing:0.5px;">
        &#9888;&nbsp; {count} Bill(s) &mdash; Payment Changed After Export
      </p>
      <p style="margin:0 0 10px; font-size:13px; color:{near_black};">
        Sage 50 still shows the <strong>original payment</strong> for each bill below,
        but Ramp has since cancelled, reversed, or replaced it.
      </p>
      {rows}
    </td>
  </tr>
</table>"""

_SKIPPED_ROW = (
    '<p style="margin:4px 0; font-size:13px; color:{near_black};">'
    '<strong>{date}&nbsp;&nbsp;{merchant}</strong>'
    '&nbsp;&nbsp;<a href="{ramp_url}" style="font-size:11px; color:{teal}; '
    'text-decoration:none;">Fix in Ramp &#8250;</a><br>'
    '<span style="color:{mid_gray}; font-size:12px;">{reasons}</span></p>'
)


def build_card_email(
    count: int,
    gen_date: str,
    skipped: list[dict],
) -> tuple[str, str]:
    """Return (html, plain_text) for a card transaction export notification."""
    import_path = (
        "File &rsaquo; Select Import/Export &rsaquo; "
        "Accounts Payable &rsaquo; Purchases Journal &rsaquo; Import"
    )
    return _build(
        heading="Card Transactions Ready for Import",
        intro=f"{count} card transaction(s) are ready to import into Sage 50.",
        import_path=import_path,
        gen_date=gen_date,
        skipped=skipped,
    )


def build_billpay_email(
    count: int,
    gen_date: str,
    skipped: list[dict],
) -> tuple[str, str]:
    """Return (html, plain_text) for a bill payment export notification."""
    import_path = (
        "1. <strong>sage_bill_purchases_*.csv</strong> &rsaquo; "
        "File &rsaquo; Select Import/Export &rsaquo; Accounts Payable &rsaquo; Purchases Journal &rsaquo; Import"
        "<br>2. <strong>sage_bill_payments_*.csv</strong> &rsaquo; "
        "File &rsaquo; Select Import/Export &rsaquo; Accounts Payable &rsaquo; Payments Journal &rsaquo; Import"
    )
    return _build(
        heading="Bill Payments Ready for Import",
        intro=f"{count} bill payment(s) are ready to import into Sage 50. Two files are attached.",
        import_path=import_path,
        gen_date=gen_date,
        skipped=skipped,
    )


def build_card_payment_email(
    count: int,
    gen_date: str,
    skipped: list[dict],
) -> tuple[str, str]:
    """Return (html, plain_text) for a card statement payment export notification."""
    import_path = (
        "<strong>Import order matters &mdash; do not skip step 1:</strong><br>"
        "1. Import card transactions Purchases Journal first &mdash; "
        "if not already imported from today&rsquo;s export<br>"
        "2. Then import this file:<br>"
        "&nbsp;&nbsp;File &rsaquo; Select Import/Export &rsaquo; "
        "Accounts Payable &rsaquo; Payments Journal &rsaquo; Import"
    )
    return _build(
        heading="Card Payments Ready for Import",
        intro=f"{count} card invoice payment(s) are ready to import into Sage 50.",
        import_path=import_path,
        gen_date=gen_date,
        skipped=skipped,
    )


def build_card_combined_email(
    purchase_count: int,
    payment_count: int,
    gen_date: str,
    skipped: list[dict],
) -> tuple[str, str]:
    """Return (html, plain_text) when card_payment.py auto-exports SYNC_READY transactions
    alongside the Payments Journal CSV (used when main.py runs weekly but payment runs daily)."""
    import_path = (
        "<strong>Import both files in this order:</strong><br>"
        "1. <strong>sage_card_transactions_*.csv</strong> &rsaquo; "
        "File &rsaquo; Select Import/Export &rsaquo; Accounts Payable &rsaquo; "
        "Purchases Journal &rsaquo; Import<br>"
        "2. <strong>sage_card_payments_*.csv</strong> &rsaquo; "
        "File &rsaquo; Select Import/Export &rsaquo; Accounts Payable &rsaquo; "
        "Payments Journal &rsaquo; Import"
    )
    return _build(
        heading="Card Transactions &amp; Payments Ready for Import",
        intro=(
            f"{purchase_count} card transaction(s) and {payment_count} invoice payment(s) "
            "are attached. Import the Purchases Journal first, then the Payments Journal."
        ),
        import_path=import_path,
        gen_date=gen_date,
        skipped=skipped,
    )


def build_card_payment_not_exported_email(
    count: int,
    gen_date: str,
    items: list[dict],
) -> tuple[str, str]:
    """Return (html, plain_text) when payment export is blocked by unexported card transactions."""
    return _build(
        heading="Card Payments &mdash; Export On Hold",
        intro=(
            f"{count} transaction(s) in the current statement have not yet been exported "
            "via the card transaction (Purchases Journal) export. "
            "The Payments Journal CSV will be sent automatically once all transactions are exported."
        ),
        import_path=None,
        gen_date=gen_date,
        skipped=items,
        not_exported=True,
    )


def build_card_payment_pending_email(
    count_skipped: int,
    gen_date: str,
    skipped: list[dict],
) -> tuple[str, str]:
    """Return (html, plain_text) when card payment export is blocked by missing Vendor IDs."""
    return _build(
        heading="Card Payments &mdash; Action Required",
        intro=(
            f"{count_skipped} transaction(s) in the current statement are missing a Vendor ID. "
            "The Payments Journal export is on hold until all transactions are resolved."
        ),
        import_path=None,
        gen_date=gen_date,
        skipped=skipped,
        pending=True,
    )


def build_reimbursement_email(
    count: int,
    gen_date: str,
    skipped: list[dict],
) -> tuple[str, str]:
    """Return (html, plain_text) for a reimbursement export notification."""
    import_path = (
        "File &rsaquo; Select Import/Export &rsaquo; "
        "General Ledger &rsaquo; General Journal &rsaquo; Import"
    )
    return _build(
        heading="Reimbursements Ready for Import",
        intro=f"{count} reimbursement(s) are ready to import into Sage 50.",
        import_path=import_path,
        gen_date=gen_date,
        skipped=skipped,
    )


def build_billpay_payment_changed_email(
    count: int,
    gen_date: str,
    items: list[dict],
    has_csv: bool,
) -> tuple[str, str]:
    """Return (html, plain_text) when bills already exported to Sage had their
    Ramp payment cancelled, reversed, or replaced afterward."""
    # Which fix applies depends on whether the original check is already
    # cleared on a bank reconciliation in Sage, which the exporter can't see.
    # Sage hides cleared checks from Void Checks, and voiding one would undo a
    # finished reconciliation (Appalachian Trades 9GU7V8ZEBK: cleared on the
    # 11/30 statement, money returned by Ramp 12/14, reissued 12/15).
    check_step = (
        "<strong>First, find each original payment</strong> listed below in "
        "Tasks &rsaquo; Void Checks (use the cash account on the payment).<br><br>"
    )
    when_cancelled = "the day Ramp cancelled or returned it (bill&rsquo;s Activity tab in Ramp)"
    if has_csv:
        import_path = (
            check_step
            + "<strong>A. The check is in the Void Checks list</strong> (not cleared yet):<br>"
            f"1. Void it, with the void date set to {when_cancelled}. Skip if already voided.<br>"
            "2. Import <strong>sage_bill_payments_changed_*.csv</strong>: "
            "File &rsaquo; Select Import/Export &rsaquo; Accounts Payable &rsaquo; Payments Journal &rsaquo; Import<br><br>"
            "<strong>B. The check is not in the list</strong> (already cleared on a bank "
            "reconciliation, so the money left the bank and came back):<br>"
            "Do not void it, do not change the old reconciliation, and do not import the CSV.<br>"
            f"1. In Receipts, record the money coming back as a deposit, dated {when_cancelled}, "
            "coded to the same expense account as the original invoice.<br>"
            "2. Record the replacement payment shown below as a payment applied to expenses, "
            "coded to that same expense account (not applied to the invoice).<br><br>"
            "Either way, do not re-import the purchase. The invoice is already in Sage."
        )
        intro = (
            f"{count} bill(s) already exported to Sage 50 had their Ramp payment changed. "
            "Replacement payments that have completed are in the attached Payments Journal CSV."
        )
    else:
        import_path = (
            check_step
            + "<strong>A. The check is in the Void Checks list</strong> (not cleared yet): "
            f"void it, with the void date set to {when_cancelled}.<br><br>"
            "<strong>B. The check is not in the list</strong> (already cleared on a bank "
            "reconciliation): do not void it. In Receipts, record the money coming back "
            f"as a deposit, dated {when_cancelled}, coded to the same expense account as "
            "the original invoice.<br><br>"
            "Any replacement payment will be emailed automatically once it completes. "
            "If you used option B, record it by hand as described in that email, not by importing the CSV."
        )
        intro = (
            f"{count} bill(s) already exported to Sage 50 had their Ramp payment "
            "cancelled or reversed. No replacement payment has completed yet."
        )
    return _build(
        heading="Bill Payments Changed After Export",
        intro=intro,
        import_path=import_path,
        gen_date=gen_date,
        skipped=items,
        payment_changed=True,
    )


def _build(
    heading: str,
    intro: str,
    gen_date: str,
    skipped: list[dict],
    import_path: str | None = None,
    pending: bool = False,
    not_exported: bool = False,
    payment_changed: bool = False,
) -> tuple[str, str]:
    fmt = dict(
        navy=NAVY, teal=TEAL, yellow=YELLOW, cream=CREAM,
        light_gray=LIGHT_GRAY, mid_gray=MID_GRAY, near_black=NEAR_BLACK,
        logo_url=LOGO_URL, wordmark_url=WORDMARK_URL,
    )

    import_box = _IMPORT_BOX.format(import_path=import_path, **fmt) if import_path else ""

    if skipped:
        rows_html = "".join(
            _SKIPPED_ROW.format(
                date=s["date"],
                merchant=s["merchant"],
                reasons=" &bull; ".join(s["reasons"]),
                ramp_url=s.get("ramp_url", ""),
                **fmt,
            )
            for s in skipped
        )
        if payment_changed:
            box_template = _SKIPPED_BOX_PAYMENT_CHANGED
        elif not_exported:
            box_template = _SKIPPED_BOX_NOT_EXPORTED
        elif pending:
            box_template = _SKIPPED_BOX_PENDING
        else:
            box_template = _SKIPPED_BOX
        skipped_box = box_template.format(count=len(skipped), rows=rows_html, **fmt)
    else:
        skipped_box = ""

    html = _BASE.format(
        heading=heading,
        intro=intro,
        import_box=import_box,
        skipped_box=skipped_box,
        gen_date=gen_date,
        **fmt,
    )

    plain = f"{intro}\n"
    if import_path:
        import_path_plain = (
            import_path
            .replace("&rsaquo;", ">")
            .replace("&nbsp;", " ")
            .replace("<br>", "\n")
            .replace("<strong>", "")
            .replace("</strong>", "")
            .replace("&mdash;", "-")
            .replace("&rsquo;", "'")
            .replace("&nbsp;", " ")
        )
        plain += f"\n{import_path_plain}\n"
    if skipped:
        if payment_changed:
            label = "ACTION REQUIRED (PAYMENT CHANGED AFTER EXPORT)"
        elif not_exported:
            label = "ACTION REQUIRED (NOT YET EXPORTED)"
        elif pending:
            label = "ACTION REQUIRED"
        else:
            label = "WARNING"
        plain += f"\n{label}: {len(skipped)} transaction(s):\n"
        for s in skipped:
            plain += f"  {s['date']}  {s['merchant']}\n"
            if s.get("ramp_url"):
                plain += f"    {s['ramp_url']}\n"
            for r in s["reasons"]:
                plain += f"    - {r}\n"
    plain += f"\nGenerated: {gen_date}"

    return html, plain
