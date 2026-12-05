# Drafter's frozen change for kit B2643 (seat X274: the Mailflow new message's outcome cells, gate B2641 finding m2,
# and the words fix of finding m1). ONE group 'all': edits of TWO landed files (each OLD must occur exactly once in its
# file at the moment it is applied, in order), no new file. The one product-file edit (E01) is a comment only.
# usage: edits_x274_b2643.py proto <base> <out>   copy the two files from <base> into <out>, apply the group there
#        edits_x274_b2643.py apply <clone>        apply the group in place; refuses (exit 1) BEFORE writing anything
#                                                 when an OLD is not found exactly once
#        edits_x274_b2643.py rawcheck <file> ...  print `RAW-OPENERS <n> <file>` and `RAW-OPENERS TOTAL <n>`; exit 1
#                                                 when the total is not 0 (a verbatim close is not an opener)
#        edits_x274_b2643.py rawcheck --control   print the counts of two planted texts (an opener: 2; a close: 0)
import os, shutil, sys

ROUTES = 'src/Datasec.Suite.Server/Panel/MailflowRoutes.cs'
CELLS = 'tests/Datasec.Suite.Server.Tests/PanelMailComposeCellTests.cs'
FILES = [ROUTES, CELLS]

EDITS = [
    # E01 (finding m1, comment only): the class summary's order is the read routes'; the send's own order is its <para>
    (ROUTES,
     '/// device\'s profile. Every route answers, in this order: 403 with no body for a request that did not come over HTTPS; 403\n',
     '/// device\'s profile. Every read route answers, in this order: 403 with no body for a request that did not come over HTTPS; 403\n'),
    # E02: the reflection namespace for MC07
    (CELLS,
     'using System.Net;\n',
     'using System.Net;\n'
     'using System.Reflection;\n'),
    # E03: the composer's failure kinds for MC07
    (CELLS,
     'using Datasec.Suite.Panel;\n',
     'using Datasec.Suite.Mailflow;\n'
     'using Datasec.Suite.Panel;\n'),
    # E04: the class summary names MC07 and why it reads the route's table
    (CELLS,
     '/// The Mailflow new message on the panel (MC01 to MC06): its form and its send through the landed composer. Every device\n'
     '/// request here is this class\'s ASSUMPTION of the device; every Microsoft answer is <see cref="AppGraph"/>\'s, an ASSUMPTION\n'
     '/// of each cell, never a measured Graph answer; no device is called and no mail leaves the fake. Every address, subject,\n'
     '/// body and id is synthetic and made in the test.\n',
     '/// The Mailflow new message on the panel (MC01 to MC07): its form, its send through the landed composer, and how each of\n'
     '/// the composer\'s failures is told (MC07 reads the route\'s own table, because one kind cannot be reached through a\n'
     '/// send). Every device request here is this class\'s ASSUMPTION of the device; every Microsoft answer is\n'
     '/// <see cref="AppGraph"/>\'s, an ASSUMPTION of each cell, never a measured Graph answer; no device is called and no mail\n'
     '/// leaves the fake. Every address, subject, body and id is synthetic and made in the test.\n'),
    # E05: MC05's new row
    (CELLS,
     '    [InlineData("create500")]\n',
     '    [InlineData("create500")]\n'
     '    [InlineData("createnoid")]\n'),
    # E06: MC05's arrangement of the new row (the fake's landed error body under a success status: a JSON object, no id)
    (CELLS,
     '            default:\n'
     '                graph.CreateStatus = 500;\n',
     '            case "createnoid":\n'
     '                // PLANTED: the create is answered 201 with the fake\'s error body, a JSON object that names no draft id.\n'
     '                graph.CreateStatus = 201;\n'
     '                break;\n'
     '            default:\n'
     '                graph.CreateStatus = 500;\n'),
    # E07: MC05's assertions of the new row: not sent, the one create asked with the form's subject, no send, no delete
    (CELLS,
     '            default:\n'
     '                Assert.Equal(HttpStatusCode.ServiceUnavailable, answer.StatusCode);\n',
     '            case "createnoid":\n'
     '                Assert.Equal(HttpStatusCode.OK, answer.StatusCode);\n'
     '                Assert.Equal(MailComposePage.RenderOutcome(MailSendOutcome.NotSent, PanelProfile.Standard).Html, body);\n'
     '\n'
     '                // Control: the create was asked, once, with the form\'s subject, so the outcome is told from its answer.\n'
     '                Assert.Equal(new[] { Base + "me/messages" }, graph.Addresses.Skip(before).ToArray());\n'
     '                Assert.Equal(new[] { "POST" }, methods);\n'
     '                Assert.Contains("Subject 0001", graph.DraftBody!, StringComparison.Ordinal);\n'
     '                Assert.Equal(0, sends);\n'
     '                Assert.Equal(0, deletes);\n'
     '                break;\n'
     '            default:\n'
     '                Assert.Equal(HttpStatusCode.ServiceUnavailable, answer.StatusCode);\n'),
    # E08: MC07, every kind of the composer's failure through the route's own table
    (CELLS,
     '    /// <summary>A well-formed new message with the session\'s key: two To addresses, a subject and a body.</summary>\n',
     '    [Theory(Timeout = HostRig.CellTimeoutMilliseconds)]\n'
     '    [InlineData(MailComposeFailure.MalformedDraft, MailSendOutcome.NotSent)]\n'
     '    [InlineData(MailComposeFailure.SendRefusedDraftDeleted, MailSendOutcome.NotSent)]\n'
     '    [InlineData(MailComposeFailure.SendRefusedDraftKept, MailSendOutcome.NotSent)]\n'
     '    [InlineData(MailComposeFailure.SendOutcomeUnknown, MailSendOutcome.MayHaveBeenSent)]\n'
     '    [InlineData(MailComposeFailure.DraftSpent, MailSendOutcome.MayHaveBeenSent)]\n'
     '    public Task MC07_each_kind_of_the_composer_s_failure_is_told_not_sent_or_may_have_been_sent_and_never_sent(MailComposeFailure kind, MailSendOutcome told)\n'
     '    {\n'
     '        // The route\'s own table, read by reflection: DraftSpent (its last arm) cannot be reached through a send, because\n'
     '        // the send makes and spends its draft reference in the same call, so no request of a device can pin that arm.\n'
     '        MethodInfo? outcomeOf = typeof(MailflowRoutes).GetMethod("OutcomeOf", BindingFlags.NonPublic | BindingFlags.Static, [typeof(MailComposeFailure)]);\n'
     '        Assert.NotNull(outcomeOf);\n'
     '        Assert.Equal(typeof(MailSendOutcome), outcomeOf.ReturnType);\n'
     '\n'
     '        // Control: the five rows above name every kind the composer has, so no kind is left to an arm no row reads.\n'
     '        Assert.Equal(5, Enum.GetValues<MailComposeFailure>().Length);\n'
     '        MailSendOutcome outcome = Assert.IsType<MailSendOutcome>(outcomeOf.Invoke(null, [kind]));\n'
     '        Assert.Equal(told, outcome);\n'
     '        Assert.NotEqual(MailSendOutcome.Sent, outcome);\n'
     '        return Task.CompletedTask;\n'
     '    }\n'
     '\n'
     '    /// <summary>A well-formed new message with the session\'s key: two To addresses, a subject and a body.</summary>\n'),
]


def raw_openers(text):
    """Count each triple quote that OPENS a C# raw string literal. A triple quote is NOT counted when, on its own line,
    it follows a verbatim literal's opening at-quote whose text up to it holds an even number of quote characters."""
    n = 0
    q3 = '"' * 3
    at = text.find(q3)
    while at >= 0:
        start = text.rfind('\n', 0, at) + 1
        before = text[start:at]
        v = before.rfind('@"')
        if not (v >= 0 and before[v + 2:].count('"') % 2 == 0):
            n += 1
        at = text.find(q3, at + 3)
    return n


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'rawcheck':
        if sys.argv[2:] == ['--control']:
            q = '"' * 3
            print('RAW-CONTROL opener %d' % raw_openers('x = ' + q + '\nabc\n' + q + ';'))
            print('RAW-CONTROL verbatim-close %d' % raw_openers('Regex r = new(@"\\sclass=""([^""]*)' + q + ');'))
            sys.exit(0)
        total = 0
        for f in sys.argv[2:]:
            k = raw_openers(open(f, encoding='utf-8').read())
            total += k
            print('RAW-OPENERS %d %s' % (k, f))
        print('RAW-OPENERS TOTAL %d' % total)
        sys.exit(0 if total == 0 else 1)
    if mode == 'proto' and len(sys.argv) == 4:
        base, root = sys.argv[2], sys.argv[3]
        for f in FILES:
            os.makedirs(os.path.dirname(os.path.join(root, f)), exist_ok=True)
            shutil.copyfile(os.path.join(base, f), os.path.join(root, f))
    elif mode == 'apply' and len(sys.argv) == 3:
        root = sys.argv[2]
    else:
        sys.exit('usage: edits_x274_b2643.py proto <base> <out> | apply <clone> | rawcheck <file> ... | rawcheck --control')
    texts = {f: open(os.path.join(root, f), encoding='utf-8', newline='').read() for f in FILES}
    for i, (f, old, new) in enumerate(EDITS, 1):
        n = texts[f].count(old)
        print('EDIT E%02d %-32s OLD-count %d' % (i, os.path.basename(f), n))
        if n != 1:
            sys.exit('STOP: OLD not once in ' + f + ': ' + old[:60])
        texts[f] = texts[f].replace(old, new)
    for f in FILES:
        open(os.path.join(root, f), 'w', encoding='utf-8', newline='').write(texts[f])
    print('GROUP all: %d edits in %d files, 0 new files' % (len(EDITS), len(FILES)))
