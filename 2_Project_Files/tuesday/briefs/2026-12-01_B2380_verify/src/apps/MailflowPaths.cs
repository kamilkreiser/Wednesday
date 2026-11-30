namespace Datasec.Suite.Panel.Apps.Mailflow;

/// <summary>
/// Every address a Mailflow page links to or posts to, each a path of the server under <c>/panel/mailflow/</c>. The query
/// names are <c>message</c> and <c>page</c>; the form field names are <c>to</c>, <c>cc</c>, <c>subject</c>, <c>body</c>
/// and <c>key</c>.
/// </summary>
public static class MailflowPaths
{
    /// <summary>The inbox, newest first.</summary>
    public const string Inbox = "/panel/mailflow/inbox";

    /// <summary>One message's header.</summary>
    public const string Message = "/panel/mailflow/message";

    /// <summary>The new-message form (a link) and its send (a POST).</summary>
    public const string Compose = "/panel/mailflow/compose";
}
