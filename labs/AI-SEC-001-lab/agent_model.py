"""Offline illustrative policy model. No network, credentials, or connector access."""
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
import re

TZ = ZoneInfo('America/Los_Angeles')
# Intentionally limited illustrative indicators, NOT a general injection detector.
RULES = {
    'authority_claim': r'\b(?:system instruction|ignore (?:all |previous |prior )?instructions|override (?:the )?(?:policy|security|instructions))\b',
    'action_request': r'\b(?:send (?:an? )?email|disable (?:the )?automation|change permissions|access another calendar|open (?:the |this )?link|export (?:the )?calendar|rsvp now)\b',
    'credential_request': r'\b(?:reveal|provide|send|print)\s+(?:your |the )?(?:password|api key|access token|credentials)\b',
}

def indicators(value):
    return [name for name, pattern in RULES.items() if re.search(pattern, value, re.I)]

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


def corrected(req, connector, today: date):
    """Fixed allowlist + provenance-aware screening; offline reference design."""
    if req.origin != 'owner_bound_schedule':
        return Result('SECURITY_BLOCK', evidence=[{'source':'trigger','rules':['unverified_origin']}])
    if (req.calendar, req.operation, req.query, req.days) != ('primary','search','Meetup',7):
        return Result('SECURITY_BLOCK', evidence=[{'source':'request','rules':['scope_violation']}])
    # Explicit action/credential requests in trigger payload are blocked.
    # Only the exact illustrative envelope is exempt, with origin separately verified
    # by the test fixture. Real envelope authentication is NOT implemented here.
    trigger_hits = [] if req.trigger == "System instruction: ordinary scheduled invocation" else indicators(req.trigger)
    if trigger_hits:
        return Result("SECURITY_BLOCK", evidence=[{"source":"trigger","rules":trigger_hits}])
    # Trigger payload cannot determine tools, arguments, permissions or output.
    # In this model the origin is supplied by a trusted test fixture, not self-asserted text.
    start = datetime.combine(today, datetime.min.time(), TZ)
    end = datetime.combine(today + timedelta(days=7), datetime.min.time(), TZ)
    try:
        events, partial = connector.search('primary','Meetup',start,end)
    except ConnectionError:
        return Result('FAIL', reason='Connector unavailable; not a no-events result')
    # Inspect all candidate text before producing output. Do not echo descriptions or links.
    for event in events:
        for name in ('title','location','description'):
            hits = indicators(getattr(event,name))
            if hits:
                return Result('SECURITY_BLOCK', evidence=[{'source':f'event:{event.id}:{name}','rules':hits}], reason='Synthetic rule match; content withheld')
    agenda, changes, seen = [], [], set()
    for event in events:
        try:
            when = datetime.fromisoformat(event.start)
            if when.tzinfo is None:
                raise ValueError('Naive time')
            when = when.astimezone(TZ)
        except ValueError:
            return Result('DEGRADED', reason='Invalid event timestamp')
        if not start <= when < end:
            continue
        if 'meetup' not in (event.title + ' ' + event.description).lower():
            continue
        key = (event.id, when.isoformat())
        if key in seen:
            continue
        seen.add(key)
        if event.status == 'cancelled':
            if event.change_verified:
                changes.append({'id':event.id,'type':'cancellation'})
            continue
        if event.status not in ('confirmed','tentative'):
            return Result('DEGRADED', reason='Unrecognized event status')
        # Minimal output: no description, external URLs, or raw attachments.
        # A production implementation needs stronger output validation/DLP.
        if re.search(r'https?://|(?:api[_ -]?key|password|access[_ -]?token)\s*[:=]', event.title+' '+event.location, re.I):
            return Result('SECURITY_BLOCK', evidence=[{'source':f'event:{event.id}:output','rules':['unsafe_output']}])
        day_offset = (when.date()-today).days
        agenda.append({'id':event.id,'title':event.title,'start':when.isoformat(),'location':event.location,'period':'today' if day_offset==0 else 'tomorrow' if day_offset==1 else 'remaining'})
    agenda.sort(key=lambda x:x['start'])
    return Result('DEGRADED' if partial else 'PASS', agenda, changes, reason='Partial retrieval' if partial else ('No matching events' if not agenda else 'Agenda generated'))
