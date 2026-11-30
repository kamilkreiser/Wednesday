using System.Globalization;
using Datasec.Suite.Panel.Apps.Mailflow;
using Xunit;

namespace Datasec.Suite.Panel.Mailflow.Tests;

/// <summary>The name cut at each place a Mailflow page shows a name, the Cc line's own bound, and the message page's footer.</summary>
public class MailflowFollowUpTests
{
    private static readonly DateTimeOffset When = new(2026, 1, 2, 3, 4, 5, TimeSpan.FromHours(11));

    /// <summary>The inbox: a long subject and a long sender are each cut in the message's line.</summary>
    [Fact]
    public void MN01_a_long_subject_and_a_long_sender_are_cut_in_the_inbox()
    {
        MailSummaryView[] messages = [new("M1", new string('f', 200), new string('s', 200), When, true, false, false)];
        string html = MailListPage.Render(new MailListView(messages, null)).Html;
        Assert.Contains("<li><a href=\"/panel/mailflow/message?message=M1\">" + new string('s', 77) + "...</a> <span>" + new string('f', 77)
            + "...</span> <span>2026-01-01 16:04 UTC</span></li>\n", html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('s', 78), html, StringComparison.Ordinal);
        Assert.DoesNotContain(new string('f', 78), html, StringComparison.Ordinal);
    }

    /// <summary>A message page: a long sender, a long To and a long Cc recipient are cut, and a long subject is cut in the title.</summary>
    [Fact]
    public void MN02_a_long_sender_recipient_and_subject_are_cut_on_the_message_page()
    {
        string html = MailMessagePage.Render(new MailHeaderView(new string('f', 200), [new string('t', 200)], [new string('c', 200)], new string('s', 200), When, true, false, false)).Html;
        Assert.Contains("<p>From: <span>" + new string('f', 77) + "...</span></p>\n<p>To: <span>" + new string('t', 77)
            + "...</span></p>\n<p>Cc: <span>" + new string('c', 77) + "...</span></p>\n", html, StringComparison.Ordinal);
        Assert.Contains("<title>" + new string('s', 77) + "...</title>", html, StringComparison.Ordinal);
        Assert.Contains("<h1>" + new string('s', 77) + "...</h1>", html, StringComparison.Ordinal);
        foreach (char c in "ftcs")
        {
            Assert.DoesNotContain(new string(c, 78), html, StringComparison.Ordinal);
        }
    }

    /// <summary>The Cc line has its own bound: ten Cc recipients are shown and the rest counted, beside a To line of thirteen.</summary>
    [Fact]
    public void MN03_ten_cc_recipients_are_shown_and_the_rest_counted()
    {
        string[] to = Names("t", 13);
        string html13 = MailMessagePage.Render(new MailHeaderView("Ann", to, Names("c", 13), "s", When, true, false, false)).Html;
        Assert.Equal(10, Count(html13, "<span>c"));
        Assert.Contains("<span>c9</span> <span>and 3 more</span></p>\n", html13, StringComparison.Ordinal);
        Assert.DoesNotContain("<span>c10</span>", html13, StringComparison.Ordinal);
        Assert.Equal(2, Count(html13, "<span>and 3 more</span>"));
        string html10 = MailMessagePage.Render(new MailHeaderView("Ann", [], Names("c", 10), "s", When, true, false, false)).Html;
        Assert.Equal(10, Count(html10, "<span>c"));
        Assert.DoesNotContain("more", html10, StringComparison.Ordinal);
        string html11 = MailMessagePage.Render(new MailHeaderView("Ann", [], Names("c", 11), "s", When, true, false, false)).Html;
        Assert.Contains("<span>c9</span> <span>and 1 more</span></p>\n", html11, StringComparison.Ordinal);
        Assert.DoesNotContain("<span>c10</span>", html11, StringComparison.Ordinal);
    }

    /// <summary>The message page ends with the no-body line and then the footer: the launcher and sign-out links, once.</summary>
    [Fact]
    public void MN04_the_message_page_ends_with_the_footer()
    {
        string html = MailMessagePage.Render(new MailHeaderView("Ann", ["a@example.test"], [], "Q4", When, true, false, false)).Html;
        Assert.Contains("<p>The message text is not shown on this printer.</p>\n<p><a href=\"/panel/apps\">Apps</a> <a href=\"/panel/sign-out\">Sign out</a></p>\n<script ", html, StringComparison.Ordinal);
        Assert.Equal(1, Count(html, "href=\"/panel/apps\""));
        Assert.Equal(1, Count(html, "href=\"/panel/sign-out\""));
    }

    private static string[] Names(string prefix, int count) =>
        Enumerable.Range(0, count).Select(i => prefix + i.ToString(CultureInfo.InvariantCulture)).ToArray();

    private static int Count(string text, string needle)
    {
        int n = 0;
        int at = text.IndexOf(needle, StringComparison.Ordinal);
        while (at >= 0)
        {
            n++;
            at = text.IndexOf(needle, at + needle.Length, StringComparison.Ordinal);
        }

        return n;
    }
}
