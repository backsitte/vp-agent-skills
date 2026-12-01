# Run one native Visual Paradigm CLI stage on a closed working copy.
# Adapted from the Windows Community Edition 17.3 workflow. Review the
# reopened XML and image before publishing. This helper never publishes.
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('ExportXml', 'ImportXml', 'ExportPng')]
    [string]$Action,

    [Parameter(Mandatory)]
    [string]$Project,

    [Parameter(Mandatory)]
    [string]$Path,

    [string]$Diagram,

    # Default: the newest 'Visual Paradigm*' folder under Program Files.
    [string]$VpHome = (@(Get-ChildItem -Path $env:ProgramFiles -Directory -Filter 'Visual Paradigm*' -ErrorAction SilentlyContinue |
        Sort-Object Name -Descending | Select-Object -First 1 -ExpandProperty FullName) -join ''),

    [switch]$UpgradeProject
)

$ErrorActionPreference = 'Stop'
$file = Get-Item -LiteralPath $Project
if ($file.PSIsContainer -or $file.Extension -ne '.vpp') {
    throw 'Project must be a working .vpp file.'
}
foreach ($lock in @((Join-Path $file.DirectoryName ".$($file.Name).lck"), "$($file.FullName).lck")) {
    if (Test-Path -LiteralPath $lock) {
        throw "Project lock exists: $lock. Resolve the editor session before retrying."
    }
}
$homePath = (Resolve-Path -LiteralPath $VpHome).ProviderPath
$java = Join-Path $homePath 'jre\bin\java.exe'
$bin = Join-Path $homePath 'bin'
if (!(Test-Path -LiteralPath $java -PathType Leaf) -or !(Test-Path -LiteralPath $bin -PathType Container)) {
    throw 'Set -VpHome to a Visual Paradigm installation with its bundled Java runtime.'
}

$target = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Path)
$cliArgs = @('-project', $file.FullName)
$artifact = $null
switch ($Action) {
    'ExportXml' {
        if (!(Test-Path -LiteralPath $target)) {
            [void][IO.Directory]::CreateDirectory($target)
        }
        if (!(Test-Path -LiteralPath $target -PathType Container) -or
            @(Get-ChildItem -LiteralPath $target -Force).Count) {
            throw 'ExportXml requires a fresh, empty output directory.'
        }
        $command = 'ExportXML'
        $cliArgs += @('-out', $target, '-simple', '-noimage')
        $artifact = Join-Path $target 'project.xml'
    }
    'ImportXml' {
        if (!(Test-Path -LiteralPath $target -PathType Leaf)) {
            throw 'ImportXml requires a prepared XML file.'
        }
        $xml = [xml]::new()
        $xml.XmlResolver = $null
        $xml.Load($target)
        if ($xml.DocumentElement.LocalName -cne 'Project') {
            throw 'Expected a Visual Paradigm project XML document.'
        }
        $command = 'ImportXML'
        $cliArgs += @('-file', $target, '-skipProjectProperties')
    }
    'ExportPng' {
        if (!$Diagram -or $Diagram -eq '*' -or [IO.Path]::GetExtension($target) -ne '.png') {
            throw 'ExportPng requires one internal diagram name and a .png output path.'
        }
        if ((Test-Path -LiteralPath $target) -or
            !(Test-Path -LiteralPath ([IO.Path]::GetDirectoryName($target)) -PathType Container)) {
            throw 'ExportPng requires a new file in an existing output directory.'
        }
        $command = 'ExportDiagramImage'
        $cliArgs += @('-out', $target, '-diagram', $Diagram, '-type', 'png_with_background')
        $artifact = $target
    }
}
if ($UpgradeProject) {
    $cliArgs += '-upgrade-project'
}

Push-Location -LiteralPath $bin
$previousPreference = $ErrorActionPreference
try {
    # Java prints harmless 'illegal reflective access' warnings on stderr; on Windows PowerShell 5.1
    # 'Stop' would turn them into errors. The exit code below is the real check.
    $ErrorActionPreference = 'Continue'
    & $java '-Xmx1024m' '-Djava.awt.headless=true' -cp '.;../lib/*;../ormlib/*' "com.vp.cmd.$command" @cliArgs
    if ($LASTEXITCODE -ne 0) {
        throw "$command failed with exit code $LASTEXITCODE."
    }
} finally {
    $ErrorActionPreference = $previousPreference
    Pop-Location
}

if ($artifact) {
    if (!(Test-Path -LiteralPath $artifact -PathType Leaf) -or (Get-Item -LiteralPath $artifact).Length -eq 0) {
        throw "$command did not produce the expected output: $artifact"
    }
    if ($Action -eq 'ExportXml') {
        $xml = [xml]::new()
        $xml.XmlResolver = $null
        $xml.Load($artifact)
        if ($xml.DocumentElement.LocalName -cne 'Project') {
            throw 'ExportXML did not produce a Visual Paradigm project XML document.'
        }
    } else {
        $stream = [IO.File]::OpenRead($artifact)
        try {
            $signature = [byte[]]::new(8)
            if ($stream.Read($signature, 0, 8) -ne 8 -or
                [BitConverter]::ToString($signature) -ne '89-50-4E-47-0D-0A-1A-0A') {
                throw 'ExportDiagramImage did not produce a PNG.'
            }
        } finally {
            $stream.Dispose()
        }
    }
    Write-Output $artifact
}
