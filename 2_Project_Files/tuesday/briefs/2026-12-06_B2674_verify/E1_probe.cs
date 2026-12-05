#:property PublishAot=false
// Gate B2674 probe: a verbatim copy of RegistrationId at head (namespace changed), and the paths a value takes to text.
using System.Reflection;
using System.Security.Cryptography;
using System.Text.Json;

var ok = RegistrationId.TryParse("11111111111111111111111111111111", out var id);
var v = id.Value;
void Show(string name, string text) => Console.WriteLine($"{name,-34} leaks={text.Contains(v)} | {text}");
Console.WriteLine($"parsed {ok}");
Show("ToString", id.ToString());
Show("interpolation", $"released {id}");
Show("interpolation with format", $"released {id:X}");
Show("concat", "released " + id);
Show("string.Format", string.Format("released {0}", id));
Show("tuple", (id, 11).ToString());
Show("KeyValuePair", new KeyValuePair<RegistrationId, int>(id, 11).ToString());
Show("anonymous", new { Registration = id, Job = 11 }.ToString()!);
Show("string.Join list", string.Join(",", new List<RegistrationId> { id }));
Show("Convert.ToString", Convert.ToString(id)!);
Show("record holding it", new Holder(id, 11).ToString());
Show("Dictionary KeyNotFound message", Try(() => { var d = new Dictionary<(RegistrationId, int), int>(); _ = d[(id, 11)]; }));
Show("Dictionary duplicate Add message", Try(() => { var d = new Dictionary<(RegistrationId, int), int> { [(id, 11)] = 1 }; d.Add((id, 11), 2); }));
Show("System.Text.Json", JsonSerializer.Serialize(id));
var pm = typeof(RegistrationId).GetMethod("PrintMembers", BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public);
Console.WriteLine($"PrintMembers exists={pm is not null} public={pm?.IsPublic} private={pm?.IsPrivate}");
Console.WriteLine($"IFormattable={typeof(IFormattable).IsAssignableFrom(typeof(RegistrationId))} DebuggerDisplay attrs={typeof(RegistrationId).GetCustomAttributes(typeof(System.Diagnostics.DebuggerDisplayAttribute), false).Length}");
// Control: the same struct without the override prints its value.
RegistrationIdNoMask.TryParse("11111111111111111111111111111111", out var bare);
Show("CONTROL no-mask ToString", bare.ToString());
Show("CONTROL no-mask interpolation", $"released {bare}");

// UM04 rows under OrdinalIgnoreCase, InvariantCultureIgnoreCase and Ascii.EqualsIgnoreCase
string[][] rows = {
  new[]{"café@contoso.example.test","CAFÉ@CONTOSO.EXAMPLE.TEST","True"},
  new[]{"дом@contoso.example.test","ДОМ@CONTOSO.EXAMPLE.TEST","True"},
  new[]{"café@contoso.example.test","cafe@contoso.example.test","False"},
  new[]{"café@contoso.example.test","café@contoso.example.test","False"},
  new[]{"straße@contoso.example.test","STRASSE@CONTOSO.EXAMPLE.TEST","False"},
  new[]{"pin@contoso.example.test","PİN@CONTOSO.EXAMPLE.TEST","False"},
};
var n = 0;
foreach (var r in rows) {
  n++;
  var ord = string.Equals(r[1], r[0], StringComparison.OrdinalIgnoreCase);
  var inv = string.Equals(r[1], r[0], StringComparison.InvariantCultureIgnoreCase);
  var asc = System.Text.Ascii.EqualsIgnoreCase(r[1], r[0]);
  Console.WriteLine($"UM04 row {n}: expected {r[2]} ordinalIC {ord} invariantIC {inv} asciiIC {asc}");
}
Console.WriteLine($"runtime {System.Runtime.InteropServices.RuntimeInformation.FrameworkDescription} invariantGlobalization={AppContext.TryGetSwitch("System.Globalization.Invariant", out var inv2) && inv2}");

static string Try(Action a) { try { a(); return "no exception"; } catch (Exception e) { return e.GetType().Name + ": " + e.Message; } }

record Holder(RegistrationId Registration, int Job);

public readonly record struct RegistrationId
{
    private const int TextLength = 32;
    private RegistrationId(string value) { Value = value; }
    public string Value { get; }
    public static bool TryParse(string? text, out RegistrationId id)
    {
        if (text is { Length: TextLength }) { id = new RegistrationId(text); return true; }
        id = default; return false;
    }
    public override string ToString() => "[registration]";
}

public readonly record struct RegistrationIdNoMask
{
    private RegistrationIdNoMask(string value) { Value = value; }
    public string Value { get; }
    public static bool TryParse(string? text, out RegistrationIdNoMask id) { id = new RegistrationIdNoMask(text!); return true; }
}
