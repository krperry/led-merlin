; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{0D9D17D7-37B6-5FB3-A421-E918BA2653CF}
AppName=LED Merlin
AppVersion={#AppVersion}
AppVerName=LED Merlin {#AppVersion}
DefaultDirName={autopf}\LED Merlin
DefaultGroupName=LED Merlin
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDMerlinSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDMerlin.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDMerlin\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Merlin"; Filename: "{app}\LEDMerlin.exe"
Name: "{autodesktop}\LED Merlin"; Filename: "{app}\LEDMerlin.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDMerlin.exe"; Description: "&Play LED Merlin now"; Flags: nowait postinstall skipifsilent
