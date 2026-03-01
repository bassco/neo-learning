-- Module for configuration management

local M = {}

M.defaults = {
    theme = "dark",
    font_size = 14,
    line_numbers = true,
    auto_save = false,
    tab_width = 4,
}

function M.setup(opts)
    opts = opts or {}
    local config = vim.tbl_deep_extend("force", M.defaults, opts)

    if config.theme == "dark" then
        vim.o.background = "dark"
    else
        vim.o.background = "light"
    end

    vim.o.tabstop = config.tab_width
    vim.o.shiftwidth = config.tab_width
    vim.o.number = config.line_numbers

    return config
end

function M.get(key)
    if M.defaults[key] ~= nil then
        return M.defaults[key]
    end
    return nil
end

function M.set(key, value)
    if M.defaults[key] ~= nil then
        M.defaults[key] = value
        return true
    end
    return false
end

local function validate_config(config)
    local errors = {}

    if type(config.font_size) ~= "number" then
        table.insert(errors, "font_size must be a number")
    elseif config.font_size < 8 or config.font_size > 72 then
        table.insert(errors, "font_size must be between 8 and 72")
    end

    if type(config.tab_width) ~= "number" then
        table.insert(errors, "tab_width must be a number")
    elseif config.tab_width < 1 or config.tab_width > 8 then
        table.insert(errors, "tab_width must be between 1 and 8")
    end

    local valid_themes = { "dark", "light", "auto" }
    local theme_valid = false
    for _, theme in ipairs(valid_themes) do
        if config.theme == theme then
            theme_valid = true
            break
        end
    end
    if not theme_valid then
        table.insert(errors, "invalid theme: " .. tostring(config.theme))
    end

    return #errors == 0, errors
end

function M.load_from_file(path)
    local file = io.open(path, "r")
    if not file then
        return nil, "Could not open file: " .. path
    end

    local content = file:read("*a")
    file:close()

    local ok, result = pcall(function()
        return loadstring("return " .. content)()
    end)

    if not ok then
        return nil, "Failed to parse config: " .. tostring(result)
    end

    local valid, errors = validate_config(result)
    if not valid then
        return nil, "Invalid config: " .. table.concat(errors, ", ")
    end

    return result
end

return M
