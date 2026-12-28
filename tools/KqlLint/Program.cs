using Kusto.Language;

if (args.Length == 0 || args.Any(path => !Directory.Exists(path)))
{
    Console.Error.WriteLine("Usage: KqlLint <generated-directory> [additional-kql-directory ...]");
    return 2;
}

var files = args.SelectMany(path => Directory.GetFiles(path, "*.kql", SearchOption.AllDirectories)).Distinct().ToArray();
if (files.Length == 0)
{
    Console.Error.WriteLine("No KQL files found");
    return 1;
}

var errors = 0;
foreach (var file in files)
{
    var code = KustoCode.Parse(File.ReadAllText(file));
    foreach (var diagnostic in code.GetDiagnostics())
    {
        if (diagnostic.Severity.ToString() == "Error")
        {
            Console.Error.WriteLine($"{file}: {diagnostic}");
            errors++;
        }
    }
}
Console.WriteLine($"Parsed {files.Length} KQL queries; {errors} syntax errors");
return errors == 0 ? 0 : 1;
