local skynet = require "skynet"
local harbor = require "skynet.harbor"

skynet.start(function()
    skynet.error("Hello Skynet!")
    skynet.timeout(10, function()
        skynet.error("Exit skynet")
        skynet.exit()
    end)
end)

