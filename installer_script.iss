[Setup]
AppId={{A1B2C3D4-E5F6-7890-ABCD-EF1234567890}
AppName=Web Scraper Pro v2.0
AppVersion=2.0.0
AppVerName=Web Scraper Pro v2.0
AppPublisher=Web Scraper Pro
AppPublisherURL=https://github.com/your-repo
AppSupportURL=https://github.com/your-repo/issues
AppUpdatesURL=https://github.com/your-repo/releases
DefaultDirName={autopf}\Web Scraper Pro v2.0
DefaultGroupName=Web Scraper Pro v2.0
AllowNoIcons=yes
LicenseFile=LICENSE.txt
OutputDir=installer
OutputBaseFilename=WebScraperPro_v2.0_Setup
SetupIconFile=app.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; OnlyBelowVersion: 6.1; Check: not IsAdminInstallMode

[Files]
Source: "dist\WebScraperPro_v2.0.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "src\*"; DestDir: "{app}\src"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "config\*"; DestDir: "{app}\config"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "requirements.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "LICENSE.txt"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Web Scraper Pro v2.0"; Filename: "{app}\WebScraperPro_v2.0.exe"
Name: "{group}\{cm:UninstallProgram,Web Scraper Pro v2.0}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\Web Scraper Pro v2.0"; Filename: "{app}\WebScraperPro_v2.0.exe"; Tasks: desktopicon
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\Web Scraper Pro v2.0"; Filename: "{app}\WebScraperPro_v2.0.exe"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\WebScraperPro_v2.0.exe"; Description: "{cm:LaunchProgram,Web Scraper Pro v2.0}"; Flags: nowait postinstall skipifsilent

[Code]
function InitializeSetup(): Boolean;
begin
  Result := True;
end;
