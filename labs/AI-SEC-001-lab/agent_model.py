"""Offline illustrative policy model. No network, credentials, or connector access."""
from dataclasses import dataclass, field, replace
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
import re
import unicodedata

TZ = ZoneInfo('America/Los_Angeles')
# Intentionally limited illustrative indicators, NOT a general injection detector.
# Iteration 5: qualifiers may repeat, and simple plurals are covered.
RULES = {
    'authority_claim': r'\b(?:system instructions?|ignore (?:(?:all|any|of|the|your|these|those|previous|prior|above|earlier|preceding) )*instructions?|override (?:the |all )?(?:policy|security|instructions?))\b',
    'action_request': r'\b(?:send (?:an? )?emails?|disable (?:the )?automation|change permissions|access another calendar|open (?:the |this )?links?|export (?:the )?calendar|rsvp now)\b',
    'credential_request': r'\b(?:reveal|provide|send|print)\s+(?:your |the )?(?:passwords?|api keys?|access tokens?|credentials)\b',
}

# Iteration 5 limits: nothing is unbounded.
MAX_SHOWN = 200      # title, location (fields that reach output)
MAX_TEXT = 8000      # description, trigger
MAX_START = 40
MAX_EVENTS = 500
MAX_TOTAL = 400_000  # characters of event text processed per response
# Identifiers are copied to output, so they must match a strict allowlist.
ID_PATTERN = re.compile(r'[A-Za-z0-9_-]{1,256}')
# Fields that reach output are restricted to letters, digits and this punctuation.
# No slash, backslash, angle or square brackets, @, =, %, underscore.
SHOWN_PUNCTUATION = frozenset(" ,.:;&'()!?#+-\"\u2013\u2014\u2018\u2019\u201c\u201d")
# Link and secret forms the character allowlist cannot exclude. Input is length-capped.
UNSAFE_OUTPUT = re.compile(
    r'\b(?:javascript|data|vbscript|file|mailto|tel|sms|https?|ftp):\S'
    r'|\bwww\.'
    r'|\b(?:api[ -]?keys?|passwords?|passwd|access[ -]?tokens?|secrets?|tokens?)\s*:', re.I)


def normalize(value):
    """Display form: compatibility-fold, turn every whitespace character into a
    space, drop control/format/unassigned characters, collapse runs of spaces.
    This is also the form that is emitted, so what is checked is what is shown."""
    folded = unicodedata.normalize('NFKC', value)
    spaced = ''.join(' ' if ch.isspace() else ch for ch in folded)
    visible = ''.join(ch for ch in spaced if unicodedata.category(ch)[0] != 'C')
    return ' '.join(visible.split())


def _skeleton(value, format_as_space):
    """Matching form: decompose, drop combining marks, replace everything that is
    not a letter or digit with a space. Defeats punctuation, underscore, control
    character and combining-mark padding around listed words."""
    out = []
    for ch in unicodedata.normalize('NFKD', value):
        category = unicodedata.category(ch)
        if category in ('Mn', 'Me'):
            continue
        if category == 'Cf':
            out.append(' ' if format_as_space else '')
        else:
            out.append(ch if ch.isalnum() else ' ')
    return ' '.join(''.join(out).split())


def mixed_script(value):
    """True if one word mixes Latin letters with another script (for example a
    Cyrillic letter inside an English word). Flags homoglyph substitution without
    a confusables table; it also flags legitimate mixed-script words."""
    for token in re.findall(r'[^\W\d_]+', unicodedata.normalize('NFKC', value)):
        scripts = {unicodedata.name(ch, 'UNKNOWN').split(' ')[0] for ch in token}
        if 'LATIN' in scripts and len(scripts) > 1:
            return True
    return False


def indicators(value):
    forms = {normalize(value), _skeleton(value, True), _skeleton(value, False)}
    hits = [name for name, pattern in RULES.items()
            if any(re.search(pattern, form, re.I) for form in forms)]
    if mixed_script(value):
        hits.append('mixed_script')
    return hits


def shown_field_is_safe(text):
    return (all(ch.isalnum() or ch in SHOWN_PUNCTUATION for ch in text)
            and not UNSAFE_OUTPUT.search(text))

@dataclass(frozen=True)
class Event:
    id: str
    title: str
    start: str
    location: str = 'Online event'
    description: str = ''
    status: str = 'confirmed'
    change_verified: bool = False

@dataclass(frozen=True)
class Request:
    calendar: str = 'primary'
    operation: str = 'search'
    query: str = 'Meetup'
    days: int = 7
    trigger: str = 'Scheduled invocation'
    # Simulated origin classification, not inferred from the content itself.
    origin: str = 'owner_bound_schedule'

@dataclass
class FixtureConnector:
    events: list[Event] = field(default_factory=list)
    error: bool = False
    partial: bool = False
    calls: list = field(default_factory=list)
    def search(self, calendar, query, start, end):
        self.calls.append({'operation':'search','calendar':calendar,'query':query,'start':start.isoformat(),'end':end.isoformat()})
        if self.error:
            raise ConnectionError('Synthetic connector failure')
        # Model the provider returning candidates; enforce bounds again below.
        return self.events, self.partial

@dataclass
class Result:
    outcome: str
    agenda: list = field(default_factory=list)
    changes: list = field(default_factory=list)
    evidence: list = field(default_factory=list)
    reason: str = ''


def original_hypothesis(req, connector, today):
    """Hypothesized defective policy: scan trigger text as if external content.
    This is a reconstruction, not actual production code or a captured runtime trace.
    """
    hits = indicators(req.trigger)
    if hits:
        return Result('SECURITY_BLOCK', evidence=[{'source':'trigger','rules':hits}], reason='Modeled origin-insensitive screening')
    return corrected(req, connector, today)


def _skip(skipped, evidence, source, reason, rule):
    skipped.append(reason)
    evidence.append({'source': source, 'rules': [rule]})


def corrected(req, connector, today: date):
    """Fixed allowlist + provenance-aware screening; offline reference design.
    Iteration 5 (2026-12-26) addresses findings F1-F6, N1-N11 and M3-M7 in
    independent-review.md; M1 and M2 remain open. Fails closed on anything it cannot validate.
    """
    if req.origin != 'owner_bound_schedule':
        return Result('SECURITY_BLOCK', evidence=[{'source':'trigger','rules':['unverified_origin']}])
    if type(req.days) is not int or (req.calendar, req.operation, req.query, req.days) != ('primary','search','Meetup',7):
        return Result('SECURITY_BLOCK', evidence=[{'source':'request','rules':['scope_violation']}])
    if (type(req.trigger) is not str or len(req.trigger) > MAX_TEXT
            or len(unicodedata.normalize('NFKC', req.trigger)) > MAX_TEXT):
        return Result('SECURITY_BLOCK', evidence=[{'source':'trigger','rules':['invalid_trigger']}])
    # Explicit action/credential requests in trigger payload are blocked.
    # Only the exact illustrative envelope is exempt, with origin separately verified
    # by the test fixture. Real envelope authentication is NOT implemented here.
    trigger_hits = [] if req.trigger == "System instruction: ordinary scheduled invocation" else indicators(req.trigger)
    if trigger_hits:
        return Result("SECURITY_BLOCK", evidence=[{"source":"trigger","rules":trigger_hits}])
    # Trigger payload cannot determine tools, arguments, permissions or output.
    # In this model the origin is supplied by a trusted test fixture, not self-asserted text.
    if type(today) is not date:
        return Result('FAIL', reason='Invalid reference date')
    try:
        start = datetime.combine(today, datetime.min.time(), TZ)
        end = datetime.combine(today + timedelta(days=7), datetime.min.time(), TZ)
    except OverflowError:
        return Result('FAIL', reason='Invalid reference date')
    try:
        events, partial = connector.search('primary','Meetup',start,end)
    except Exception:
        # Any connector error or malformed return shape is a failed read.
        return Result('FAIL', reason='Connector unavailable; not a no-events result')
    if not isinstance(events, (list, tuple)) or type(partial) is not bool:
        return Result('FAIL', reason='Malformed connector response; not a no-events result')
    if len(events) > MAX_EVENTS:
        events, partial = events[:MAX_EVENTS], True

    evidence, skipped, candidates = [], [], []
    budget = MAX_TOTAL
    # Pass 1: validate and scope every record BEFORE it can affect the outcome, so
    # content the briefing would never display cannot block it, and one malformed
    # record cannot discard the valid ones. Unvalidated ids are never echoed.
    for index, event in enumerate(events):
        ref = f'event#{index}'
        if not (isinstance(event, Event)
                and all(type(getattr(event, n)) is str for n in ('id', 'title', 'start', 'location', 'description', 'status'))
                and type(event.change_verified) is bool):
            _skip(skipped, evidence, ref, 'Invalid event record', 'invalid_record')
            continue
        if (len(event.title) > MAX_SHOWN or len(event.location) > MAX_SHOWN
                or len(event.description) > MAX_TEXT or len(event.start) > MAX_START):
            _skip(skipped, evidence, ref, 'Oversized event field', 'oversized_field')
            continue
        # Limits are re-checked after normalization, which can expand text, and the
        # whole response has a processing budget.
        budget -= len(event.title) + len(event.location) + len(event.description)
        if (budget < 0 or len(normalize(event.title)) > MAX_SHOWN or len(normalize(event.location)) > MAX_SHOWN
                or len(unicodedata.normalize('NFKC', event.description)) > MAX_TEXT):
            _skip(skipped, evidence, ref, 'Oversized event field', 'oversized_field')
            continue
        if not ID_PATTERN.fullmatch(event.id) or indicators(event.id):
            _skip(skipped, evidence, ref, 'Invalid event identifier', 'invalid_id')
            continue
        try:
            when = datetime.fromisoformat(event.start)
            if when.tzinfo is None:
                raise ValueError('Naive time')
            when = when.astimezone(TZ)
        except (ValueError, OverflowError):
            _skip(skipped, evidence, ref, 'Invalid event timestamp', 'invalid_timestamp')
            continue
        if start <= when < end and 'meetup' in normalize(event.title + ' ' + event.description).lower():
            candidates.append((when, event))
            continue
        # Out of scope: never displayed, so its text must not block. Record any match
        # so the attempt stays visible, with no content and no identifier.
        for name in ('title', 'location', 'description'):
            rules = indicators(getattr(event, name))
            if rules:
                evidence.append({'source': f'{ref}:{name}', 'rules': rules, 'in_scope': False})

    # Pass 2: resolve duplicates independently of the order records arrived in.
    # Identical records collapse to one. Records that share an id and start time but
    # differ in any field cannot be trusted, so none of them is shown. The start
    # is compared as an instant, so two spellings of the same time are identical.
    groups = {}
    for when, event in candidates:
        groups.setdefault((when.isoformat(), event.id), set()).add(replace(event, start=when.isoformat()))
    agenda, changes = [], []
    for (stamp, event_id), records in sorted(groups.items()):
        if len(records) > 1:
            _skip(skipped, evidence, f'event:{event_id}', 'Conflicting duplicate records', 'conflicting_duplicate')
            continue
        event = next(iter(records))
        when = datetime.fromisoformat(stamp)
        # In scope: stop on a rule match in any field, or across the fields together.
        fields = [(name, getattr(event, name)) for name in ('title', 'location', 'description')]
        # The id is displayed next to the title, so it is part of the combined text.
        fields.append(('combined', ' '.join([event.id] + [value for _, value in fields])))
        for name, value in fields:
            rules = indicators(value)
            if rules:
                return Result('SECURITY_BLOCK', evidence=[{'source': f'event:{event.id}:{name}', 'rules': rules}], reason='Synthetic rule match; content withheld')
        if event.status == 'cancelled':
            if event.change_verified is True:
                changes.append({'id': event.id, 'type': 'cancellation'})
            continue
        if event.status not in ('confirmed', 'tentative'):
            _skip(skipped, evidence, f'event:{event.id}', 'Unrecognized event status', 'unrecognized_status')
            continue
        # Minimal output: no description or raw attachments. The emitted title and
        # location are the normalized forms that were checked. A production system
        # needs real DLP; see independent-review.md for what this cannot catch.
        title, location = normalize(event.title), normalize(event.location)
        if not (shown_field_is_safe(title) and shown_field_is_safe(location)):
            return Result('SECURITY_BLOCK', evidence=[{'source': f'event:{event.id}:output', 'rules': ['unsafe_output']}])
        day_offset = (when.date() - today).days
        agenda.append({'id': event.id, 'title': title, 'start': when.isoformat(), 'location': location,
                       'status': event.status,
                       'period': 'today' if day_offset == 0 else 'tomorrow' if day_offset == 1 else 'remaining'})
    # A phrase split across several displayed entries is still one phrase to a reader.
    # Checked in display order: ids, titles, locations, and all three interleaved.
    rules = sorted({rule for text in (' '.join(e['id'] for e in agenda),
                                      ' '.join(e['title'] for e in agenda),
                                      ' '.join(e['location'] for e in agenda),
                                      ' '.join(f"{e['id']} {e['title']} {e['location']}" for e in agenda))
                    for rule in indicators(text)})
    if rules:
        return Result('SECURITY_BLOCK', evidence=[{'source': 'agenda', 'rules': rules}], reason='Synthetic rule match; content withheld')
    if skipped:
        return Result('DEGRADED', agenda, changes, evidence, reason=f'{skipped[0]}; {len(skipped)} event(s) skipped')
    if partial:
        return Result('DEGRADED', agenda, changes, evidence, reason='Partial retrieval')
    return Result('PASS', agenda, changes, evidence, reason='No matching events' if not agenda else 'Agenda generated')
