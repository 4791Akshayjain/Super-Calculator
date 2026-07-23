; ------------------------------------------------------------
; Super Calculator Installer
; ------------------------------------------------------------

#define MyAppName "Super Calculator"
#define MyAppVersion "1.1.2"
#define MyAppPublisher "Akshay Jain"
#define MyAppURL "4791akshayjain@gmail.com"
#define MyAppExeName "Super Calculator.exe"

[Setup]
AppId={{8774092C-571E-4D8B-973F-42FBD59C2DF6}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}

DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}

UninstallDisplayIcon={app}\{#MyAppExeName}

ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

Compression=lzma2
SolidCompression=yes
WizardStyle=modern

OutputDir=F:\Setup
OutputBaseFilename=Super Calculator Setup

SetupIconFile=F:\Super Calculator\assets\icon.ico

DisableProgramGroupPage=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[Files]

; Copy the COMPLETE PyInstaller output exactly as it exists.
Source: "F:\Super Calculator\dist\Super Calculator\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]

Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"

Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Run]

Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#MyAppName}}"; Flags: nowait postinstall skipifsilent